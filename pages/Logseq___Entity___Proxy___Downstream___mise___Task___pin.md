logseq-entity:: [[Logseq/Entity/Mise/Task]]
task-owner:: [[Person/codekiln/GitHub/logseq-encode-garden]]
task-config-root:: .
task-name:: logseq:entity:proxy:downstream:pin
task-entrypoint:: mise-tasks/logseq/entity/proxy/downstream/pin
task-files:: {"mise-tasks/logseq/entity/proxy/downstream/pin":"mise-tasks/logseq/entity/proxy/downstream/pin","mise-tasks/logseq/entity/proxy/downstream/lib/proxies.py":"mise-tasks/logseq/entity/proxy/downstream/lib/proxies.py"}
source-link:: https://github.com/codekiln/logseq-encode-garden/blob/main/mise-tasks/logseq/entity/proxy/downstream/pin
see-also:: [[Logseq/Entity/Proxy/Downstream]], [[Logseq/Entity/Proxy/Downstream/mise/Task/behind]], [[Logseq/Entity/Proxy/Downstream/How-To/Follow-a-Page-From-Another-Garden]]
- # Record the Source Commit a Page Reflects
	- Writes `proxy-source-commit`, and the other keys a [[Logseq/Entity/Proxy/Downstream]] page carries, so the commit is never typed by hand. Run it with no page to settle every page whose source has not changed, and with page names after bringing those pages in line with their source.
	- ## Invocation
		- With no page, from the garden's checkout or naming it with `--garden`:
			- ~~~sh
			  mise run logseq:entity:proxy:downstream:pin --garden /path/to/garden
			  ~~~
		- With pages, given relative to the garden's root:
			- ~~~sh
			  mise run logseq:entity:proxy:downstream:pin --garden /path/to/garden 'Meta/Entities/Decision/Human.md'
			  ~~~
	- ## Inputs and outputs
		- With no page, each page that has no `proxy-source-commit`, and whose source has no commit since the page's `proxy-last-sync-date`, gets the source's newest commit. Its date stays, since nothing was read. A page whose source did change is left for a reader.
		- With pages, each named page gets the source's newest commit and today's date. A page whose source is missing, or that carries no `proxy-for`, is named and the task exits 1.
		- With no page, every page that carries `proxy-for` and has no `proxy-update-guide` gains one, and so does each page named.
	- ## Side effects
		- Changes only those property lines, in place, in the property form the page already uses. The body and every other property stay byte for byte. Nothing is committed.
	- ## Dependencies and access
		- git and Python 3.10 or later; the task uses only the standard library. Under mise, the file's own metadata supplies Python. Without mise, run the file with `python3`.
		- The source's history is read from a local clone. On a machine with [[ghq]], that is the clone ghq lists, and a source ghq has no clone of is reported as `not-cloned`. On a machine without ghq, the task keeps a clone of each source under `~/.cache/garden-proxies/`, made on first use with the machine's own git credentials.
	- ## Source and help
		- [The pin file task](https://github.com/codekiln/logseq-encode-garden/blob/main/mise-tasks/logseq/entity/proxy/downstream/pin) and [the module it shares with behind](https://github.com/codekiln/logseq-encode-garden/blob/main/mise-tasks/logseq/entity/proxy/downstream/lib/proxies.py). `mise run logseq:entity:proxy:downstream:test` in this garden runs their test.
		- ~~~sh
		  mise run logseq:entity:proxy:downstream:pin --help
		  ~~~
