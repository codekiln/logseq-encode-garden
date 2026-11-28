"""Rotate a Backblaze B2 application key whose ID and secret live in a 1Password item.

The new secret stays inside this process. It never goes to stdout or stderr, a
command-line argument, an environment variable or a file: B2 is called with
urllib, and the item is updated by piping its JSON to `op item edit` on stdin.

Steps: read the item, look up the old key's name, capabilities, bucket and
prefix, create a new key with the same settings, check that the new key
authorizes, write it to the item, read the item back and compare, then delete
the old key. When anything fails before the item is updated, the new key is
deleted again so the old one stays the only key.
"""

import argparse
import base64
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

AUTH_URL = "https://api.backblazeb2.com/b2api/v2/b2_authorize_account"
ID_FIELD = "application-key-id"
KEY_FIELD = "application-key"
NAME_FIELD = "application-key-name"


class RotateError(Exception):
    pass


def b2(url, token=None, body=None, basic=None):
    headers = {}
    if basic:
        pair = f"{basic[0]}:{basic[1]}".encode()
        headers["Authorization"] = "Basic " + base64.b64encode(pair).decode()
    elif token:
        headers["Authorization"] = token
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(url, data=data, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        try:
            detail = json.load(error)
            message = f"{detail.get('code')}: {detail.get('message')}"
        except Exception:
            message = str(error)
        name = url.rsplit("/", 1)[-1]
        raise RotateError(f"{name} failed ({error.code} {message})") from None


def authorize(key_id, key):
    return b2(AUTH_URL, basic=(key_id, key))


def api(auth, name, body):
    return b2(f"{auth['apiUrl']}/b2api/v2/{name}", token=auth["authorizationToken"], body=body)


def op_get(vault, item):
    result = subprocess.run(
        ["op", "item", "get", item, "--vault", vault, "--format", "json", "--reveal"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RotateError(f"op item get failed: {result.stderr.strip()}")
    return json.loads(result.stdout)


def field(item, label):
    for entry in item["fields"]:
        if entry.get("label") == label:
            return entry
    raise RotateError(f"1Password item {item['title']!r} has no field {label!r}")


def find_key(auth, key_id):
    start = None
    while True:
        body = {"accountId": auth["accountId"], "maxKeyCount": 1000}
        if start:
            body["startApplicationKeyId"] = start
        page = api(auth, "b2_list_keys", body)
        for key in page["keys"]:
            if key["applicationKeyId"] == key_id:
                return key
        start = page.get("nextApplicationKeyId")
        if not start:
            raise RotateError("the key in 1Password isn't in the account's key list")


def suffix(key_id):
    return "..." + key_id[-4:]


def rotate(vault, item_name, dry_run, confirm):
    item = op_get(vault, item_name)
    old_id = field(item, ID_FIELD)["value"]
    old_key = field(item, KEY_FIELD)["value"]
    old_auth = authorize(old_id, old_key)
    old = find_key(old_auth, old_id)
    if "writeKeys" not in old["capabilities"] or "deleteKeys" not in old["capabilities"]:
        raise RotateError("the key can't create and delete keys, so it can't rotate itself")
    print(f"1Password item: {item['title']!r} in vault {vault!r}")
    print(f"B2 key name:    {old['keyName']}")
    print(f"B2 key ID:      {suffix(old_id)}")
    print(f"bucket:         {old.get('bucketId') or 'all buckets'}")
    print(f"prefix:         {old.get('namePrefix') or 'none'}")
    print(f"capabilities:   {', '.join(sorted(old['capabilities']))}")
    if dry_run:
        print("dry run: nothing changed")
        return
    if not confirm():
        print("not rotated")
        return

    body = {"accountId": old_auth["accountId"], "keyName": old["keyName"],
            "capabilities": old["capabilities"]}
    for name in ("bucketId", "namePrefix"):
        if old.get(name):
            body[name] = old[name]
    new = api(old_auth, "b2_create_key", body)
    new_id, new_key = new["applicationKeyId"], new["applicationKey"]
    print(f"created {suffix(new_id)}")

    try:
        new_auth = authorize(new_id, new_key)
        field(item, ID_FIELD)["value"] = new_id
        field(item, KEY_FIELD)["value"] = new_key
        field(item, NAME_FIELD)["value"] = new["keyName"]
        result = subprocess.run(
            ["op", "item", "edit", item["id"], "--vault", vault],
            input=json.dumps(item), capture_output=True, text=True,
        )
        if result.returncode != 0:
            raise RotateError(f"op item edit failed: {result.stderr.strip()}")
        check = op_get(vault, item["id"])
        if field(check, ID_FIELD)["value"] != new_id or field(check, KEY_FIELD)["value"] != new_key:
            raise RotateError("1Password item doesn't hold the new key after the edit")
    except BaseException:
        try:
            api(old_auth, "b2_delete_key", {"applicationKeyId": new_id})
            print(f"deleted the new key {suffix(new_id)} again; the old key is unchanged",
                  file=sys.stderr)
        except RotateError as error:
            print(f"couldn't delete the new key {suffix(new_id)}: {error}", file=sys.stderr)
        raise
    print(f"stored {suffix(new_id)} in 1Password item {item['title']!r}")

    try:
        api(new_auth, "b2_delete_key", {"applicationKeyId": old_id})
    except RotateError as error:
        raise RotateError(f"1Password holds the new key, but deleting the old key "
                          f"{suffix(old_id)} failed: {error}") from None
    print(f"deleted the old key {suffix(old_id)}")


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--vault", default="codekiln")
    parser.add_argument("--item", default="Backblaze")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    if not args.dry_run and not (sys.stdin.isatty() and sys.stdout.isatty()):
        print("b2:rotate-key: run this in a terminal; it doesn't rotate when stdin or stdout"
              " is a pipe (use --dry-run to check the key)", file=sys.stderr)
        return 2
    def confirm():
        try:
            answer = input("Replace this key with a new one and delete it? Type 'rotate': ")
        except EOFError:
            answer = ""
        return answer.strip() == "rotate"

    try:
        rotate(args.vault, args.item, args.dry_run, confirm)
    except RotateError as error:
        print(f"b2:rotate-key: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    os.umask(0o077)
    sys.exit(main(sys.argv[1:]))
