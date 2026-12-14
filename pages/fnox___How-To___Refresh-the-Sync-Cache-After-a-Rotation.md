tags:: [[Diataxis/How To]]
logseq-entity:: [[Logseq/Entity/Diataxis/How To]]
see-also:: [[fnox/Golden Path]], [[fnox/Daemon]], [[Secret/Rotation]]

- # How to refresh the [[fnox]] sync cache after rotating a secret
	- ## Overview
		- After a secret is rotated in [[1Password]] or another vault, fnox keeps serving the old value from `fnox.local.toml` until you sync again. The upstream service then rejects the old value, often with a 401 or 403 that looks like a permissions problem.
		- On [[2026-12-14 Mon]] a LangSmith API key rotated in 1Password kept failing with 403 in a project on the [[fnox/Golden Path]], until `fnox sync` refreshed the cache.
		- Source: the fnox guides [Local sync cache](https://fnox.jdx.dev/guide/sync), [Troubleshooting](https://fnox.jdx.dev/guide/troubleshooting) and [Shell integration](https://fnox.jdx.dev/guide/shell-integration), and `src/commands/check.rs`, read from a local clone of [jdx/fnox](https://github.com/jdx/fnox) at commit `e9a5d40` (2026-12-14, after v1.52.0).
	- ## Prerequisites
		- A project whose `fnox.local.toml` holds `sync` entries, written by `fnox sync --provider sync-age --local-file`.
		- The sync reads every cached secret from the vault again. With 1Password's desktop integration that means a Touch ID prompt, so an agent says which items it will read before running it, per [[My/AI/Rule/Tell me before you ask 1Password for a secret]].
	- ## Steps
		- ### 1. Re-sync every checkout that has a cache
			- `fnox sync --local-file` writes next to the config it discovers, so each checkout and each [[Git/Worktree]] has its own `fnox.local.toml` and its own copy of the old ciphertext. Refreshing the registered checkout leaves the worktrees stale.
			- In one checkout, from its root and without `-c`:
				- ~~~bash
				  fnox sync --provider sync-age --local-file --force
				  ~~~
			- To refresh only the secrets from one provider, add `--source <provider>`; to refresh named secrets, list them after the flags. `--dry-run` previews what it would write.
			- Across a repository's worktrees:
				- ~~~bash
				  git worktree list --porcelain | awk '/^worktree /{print $2}' | while read -r dir; do
				    [ -f "$dir/fnox.local.toml" ] && (cd "$dir" && fnox sync --provider sync-age --local-file --force)
				  done
				  ~~~
		- ### 2. Clear the daemon, if it is on
			- The [[fnox/Daemon]] keeps its own in-memory copy and does not notice the vault change. Since v1.52.0 it drops values resolved under an older config, and a sync rewrites `fnox.local.toml`, but clearing it removes any doubt:
				- ~~~bash
				  fnox daemon clear
				  ~~~
		- ### 3. Restart whatever already holds the old value
			- `fnox exec` puts values into a command's environment when it starts, so a running dev server, test watcher or agent session keeps the old key until it restarts.
			- Shell integration reloads when `fnox.local.toml` changes, at the next prompt.
	- ## Verification
		- Run the command that failed. A 401 or 403 that persists after a sync points at the new value itself, such as missing scopes or the wrong workspace, not the cache.
		- `fnox list --sources` shows which file serves each secret, without values.
	- ## Can fnox detect a stale cache?
		- No. A `sync` entry holds only ciphertext. When a secret has one, fnox decrypts it and never calls the original provider, so nothing compares the cache with the vault.
		- `fnox check` doesn't detect it either: for a synced secret it validates the sync provider, so it confirms the ciphertext decrypts.
		- The signals left:
			- The upstream service rejecting the old value.
			- An `expires` date on the secret. Since v1.52.0 fnox warns from 14 days before that date (`expires_warn_days`), which helps with keys that expire on a schedule, such as a GitHub token. It knows nothing about an early rotation.
			- Reading straight from the provider with `fnox -c ./fnox.toml --no-daemon get KEY` bypasses both caches, but it prints the value, so an agent doesn't run it. It also fails when the provider is defined only in `fnox.local.toml`.
		- Make the rotation itself the trigger: whoever rotates a key in the vault runs step 1 in every checkout that caches it.
	- ## Troubleshooting
		- `--no-daemon` alone still reads the sync cache. Only a re-sync, or `-c ./fnox.toml` that skips `fnox.local.toml`, gets past it.
		- A sync run with `-c <path>` writes a local file that later reads don't load. Run it from the project directory.
