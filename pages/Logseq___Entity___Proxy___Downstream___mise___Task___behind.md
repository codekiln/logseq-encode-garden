logseq-entity:: [[Logseq/Entity/Mise/Task]]
task-owner:: [[Person/codekiln/GitHub/logseq-encode-garden]]
task-config-root:: .
task-name:: logseq:entity:proxy:downstream:behind
task-entrypoint:: mise-tasks/logseq/entity/proxy/downstream/behind
task-files:: {"mise-tasks/logseq/entity/proxy/downstream/behind":"mise-tasks/logseq/entity/proxy/downstream/behind","mise-tasks/logseq/entity/proxy/downstream/lib/proxies.py":"mise-tasks/logseq/entity/proxy/downstream/lib/proxies.py"}
source-link:: https://github.com/codekiln/logseq-encode-garden/blob/main/mise-tasks/logseq/entity/proxy/downstream/behind
see-also:: [[Logseq/Entity/Proxy/Downstream]], [[Logseq/Entity/Proxy/Downstream/mise/Task/pin]], [[Logseq/Entity/Proxy/Downstream/How-To/Follow-a-Page-From-Another-Garden]]
- # List the Pages Behind Their Source
	- Lists every [[Logseq/Entity/Proxy/Downstream]] page in a garden and says which ones are behind the page they follow, with the command that shows what the source changed. Run it before bringing a garden's followed pages up to date, or on a schedule to learn when one has fallen behind.
	- ## Invocation
		- Runs from the garden's checkout, or names it with `--garden`:
			- ~~~sh
			  mise run logseq:entity:proxy:downstream:behind --garden /path/to/garden
			  ~~~
		- `--no-fetch` compares against the source clones as they are. `--json` prints every page with its state, its source's clone and path, and the diff command.
	- ## Inputs and outputs
		- Reads the properties of every tracked Markdown file in the garden, as YAML frontmatter or as a Logseq property block, and fetches each source branch once.
		- Prints one line per page that is not current: its state, its path and what to read.
			- `behind` — the source file has commits after the page's `proxy-source-commit`. The line gives their number and a `git diff` command for them.
			- `unpinned` — the page has no `proxy-source-commit`. The line counts the source's commits since the page's `proxy-last-sync-date`, that day included.
			- `pin-unknown` — the recorded commit is not on the source's branch.
			- `source-missing` — the source file is gone from the branch.
			- `not-cloned` — the machine keeps its clones in ghq and has none of the source.
			- `not-versioned` — `proxy-for` is not a file address on a code forge.
		- Exits 0 when no page needs attention, 2 when a page is behind, unpinned, pin-unknown or source-missing, and 1 when the garden cannot be read. Read-only in the garden.
	- ## Dependencies and access
		- git and Python 3.10 or later; the task uses only the standard library. Under mise, the file's own metadata supplies Python. Without mise, run the file with `python3`.
		- The source's history is read from a local clone. On a machine with [[ghq]], that is the clone ghq lists, and a source ghq has no clone of is reported as `not-cloned`. On a machine without ghq, the task keeps a clone of each source under `~/.cache/garden-proxies/`, made on first use with the machine's own git credentials.
	- ## Source and help
		- [The behind file task](https://github.com/codekiln/logseq-encode-garden/blob/main/mise-tasks/logseq/entity/proxy/downstream/behind) and [the module it shares with pin](https://github.com/codekiln/logseq-encode-garden/blob/main/mise-tasks/logseq/entity/proxy/downstream/lib/proxies.py). `mise run logseq:entity:proxy:downstream:test` in this garden runs their test.
		- ~~~sh
		  mise run logseq:entity:proxy:downstream:behind --help
		  ~~~
