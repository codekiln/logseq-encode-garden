logseq-entity:: [[Logseq/Entity/Standard]]
date-created:: [[2014/10]]

- # [JSON Merge Patch (RFC 7396)](https://www.rfc-editor.org/rfc/rfc7396.html)
	- A JSON Merge Patch is a JSON document that looks like the document it changes. Each member in the patch sets that member in the target, and a `null` deletes it. Members the patch leaves out stay as they are. It can't change one item of an array or set a value to `null`, and it isn't JSON Patch (RFC 6902), which is a list of operations.
	- ## Normative links
		- [RFC 7396 info page](https://www.rfc-editor.org/info/rfc7396/), with its status and errata. RFC 7396 is an [[IETF]] Proposed Standard from October 2014, by P. Hoffman and J. Snell, and replaces RFC 7386.
		- Media type: `application/merge-patch+json`, written for the [[HTTP]] `PATCH` method, though nothing stops a program from using the same rules on a file.
	- ## Example
		- Target:
		  ~~~json
		  {"a": "b", "c": {"d": "e", "f": "g"}}
		  ~~~
		- Patch:
		  ~~~json
		  {"a": "z", "c": {"f": null}}
		  ~~~
		- Result: `a` becomes `"z"`, `f` is removed, and `d` is untouched.
		  ~~~json
		  {"a": "z", "c": {"d": "e"}}
		  ~~~
	- ## Rules
		- Objects merge recursively: for each member of a patch object, a `null` value removes that member from the target, and any other value is merged into the target's member of the same name, which is created if missing.
		- Anything that isn't an object replaces the target outright. A patch that is an array, string, number or `true`/`false` replaces the whole value at that point, so one item of an array can't be added, changed or removed: the patch carries the whole new array.
		- When the patch is an object and the target at that point isn't, the target is first treated as `{}`.
		- The rules work on parsed data, not text, so the RFC makes no promise to keep whitespace or member order. JSON has no comments, so a tool that reads a JSON-with-comments file as plain JSON can't keep them either.
	- ## Idempotence and its limits
		- Applying the same patch twice produces the same result as applying it once, which follows from the algorithm in section 2 of the RFC, so a tool can apply it on every run.
		- That also means the patch wins every time: a value someone sets by hand for a key the patch names is overwritten on the next run, and a key the patch removes with `null` is removed again if someone adds it back.
		- A patch can't set a value to `null`, because `null` means delete. It can't say "set this only if it's missing" or "remove this only if it still has this value".
		- It suits documents built mostly from objects with no meaningful `null` values, such as many application settings files; documents that keep state in arrays fit it poorly.
	- ## Related standards
		- JSON Patch, [RFC 6902](https://www.rfc-editor.org/info/rfc6902/), is a separate standard. A JSON Patch is a list of operations (`add`, `remove`, `replace`, `move`, `copy`, `test`) addressed by JSON Pointer paths. It can change one array item and set a value to `null`, which a merge patch can't. chezmoi applies JSON Patch to settings files through its `patchJsonc` template function; see [[chezmoi/Modify-Script]].
	- ## Where the garden touches it
		- [[chezmoi/Modify-Script]] can apply a merge patch to a settings file chezmoi manages only in part.
		- [dotfiles#1275 (desired-state profiles and platform adapters)](https://github.com/codekiln/dotfiles/issues/1275) designs how the dotfiles describe the settings each app should end up with. [[My/Dotfiles/Dependency-Catalog]] settles it: a settings adapter merges objects the way a merge patch does, but deletes only through its own list of paths, since `null` is a value an app can mean, and keeps an app's own array members.
