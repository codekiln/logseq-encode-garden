logseq-entity:: [[Logseq/Entity/Software/Feature]]

- # [chezmoi modify_ script](https://www.chezmoi.io/reference/target-types/#modify-file)
	- A `modify_` file in the [[chezmoi/Source/Directory]] is a script that edits a file chezmoi manages only in part. chezmoi passes the file's current contents to the script and writes what the script prints back as the file's [[chezmoi/Target/State]]. Settings the script doesn't touch, including ones an app wrote itself, stay in the file.
	- The user guide covers it under [Manage part, but not all, of a file](https://www.chezmoi.io/user-guide/manage-different-types-of-file/#manage-part-but-not-all-of-a-file) and [Handle configuration files which are externally modified](https://www.chezmoi.io/user-guide/manage-different-types-of-file/#handle-configuration-files-which-are-externally-modified).
	- ## Input and output
		- Script form: the script reads the current file on standard input and writes the complete new contents to standard output. For random access, it can copy standard input to a temporary file, edit that, and print it.
		- Template form: when the file contains the string `chezmoi:modify-template`, chezmoi deletes every line holding that string and runs the rest as a [[chezmoi/Template]], with the current contents in `.chezmoi.stdin`. The template's output becomes the new file.
		- When the file doesn't exist yet, the input is empty and the script must print the whole file.
		- Turn an existing managed file into one with `chezmoi chattr +modify <file>`.
	- ## Example
		- The user guide's example sets one key in VS Code's `settings.json` and keeps the rest:
		  ~~~
		  {{- /* chezmoi:modify-template */ -}}
		  {{- .chezmoi.stdin | default "{}" | parseJsonc
		      | addValueAtPathJsonc "/terminal.integrated.fontFamily" "FiraCode Nerd Font Mono"
		      | formatJsonc -}}
		  ~~~
		- JSONC is JSON with comments, as in [[json/jsonc]]. chezmoi's [JSONC functions](https://www.chezmoi.io/reference/templates/jsonc-functions/) read it.
		- `setValueAtPath` sets one value in JSON, JSONC, TOML or YAML, with the matching read and write functions. For plain JSON: `fromJson .chezmoi.stdin | setValueAtPath "key.nestedKey" "value" | toPrettyJson`.
	- ## Idempotence and pitfalls
		- chezmoi runs the script for `chezmoi apply`, `chezmoi diff` and `chezmoi status`, not only on apply. The script should only print the new contents and change nothing else on the machine.
		- Running the script on its own output must print that output unchanged. When it doesn't, every `chezmoi diff` shows a change and every apply rewrites the file.
		- Parsing a file and printing it again can change its formatting, key order and comments, so the first apply may change more lines than the settings named in the script. Plain `fromJson` can't read comments, so use the JSONC functions on a file that has them.
		- Handle empty input, as in the `default "{}"` above, or the script fails on a new machine.
		- A modify template must not have the `.tmpl` extension.
		- [[chezmoi/Script]] files named `run_` carry out actions; a `modify_` file only produces the contents of the one file it is named for.
	- ## Using it with JSON Merge Patch
		- A modify script could apply a [[json/Merge-Patch]] to the current file: the patch lists the settings the dotfiles own, and a `null` in it removes a setting.
		- chezmoi's documentation names no merge patch function and doesn't mention RFC 7396. The script would need its own implementation or a tool that applies merge patches.
		- chezmoi does have JSON Patch (RFC 6902) built in: [`patchJsonc`](https://www.chezmoi.io/reference/templates/jsonc-functions/patchJsonc/) applies a JSON Patch to a JSONC value, and `addValueAtPathJsonc`, `replaceValueAtPathJsonc` and `removeValueAtPathJsonc` each do one operation. A merge patch is shorter to write; a JSON Patch needs no extra tool and can reach one array item or set `null`.
		- The merge patch limits carry over: an array is replaced whole, a value can't be set to `null`, and the patch overwrites any hand edit to the keys it names on every apply.
		- [dotfiles#1275 (desired-state profiles and platform adapters)](https://github.com/codekiln/dotfiles/issues/1275) designs how the dotfiles describe the settings each app should end up with. A modify script that applies a merge patch is one possible approach there; the issue hasn't chosen it.
