logseq-entity:: [[Logseq/Entity/Diataxis/How To]]
see-also:: [[Logseq/Entity/Proxy/Downstream]], [[Logseq/Entity/Proxy/Downstream/Discussion]], [[Logseq/Entity/Proxy/Downstream/mise/Task/behind]], [[Logseq/Entity/Proxy/Downstream/mise/Task/pin]]
- # How To Follow a Page From Another Garden
	- ## Overview
		- You have two knowledge gardens, or you want to use a page from someone else's, and one garden should be in charge of the page while the other receives its updates. This page shows how to set that up and how to catch up when the source changes. It works for any Markdown garden kept in git: [[Obsidian]], [[Logseq]] or plain files, yours or a colleague's.
		- It is written so that you can give it to an AI agent working in your garden: "read this page and help me follow that page from this garden." Everything the agent needs is on this page and in three small files it names.
		- The usual case is an entity definition. For example, [the entity definitions in this garden](https://github.com/codekiln/logseq-encode-garden/tree/main/pages) are the files named `Logseq___Entity___<Name>.md`, and another garden can follow any of them.
	- ## The idea
		- For each page, one garden is **upstream**: it owns the page, and improvements are made there first. The **downstream** garden holds its own version, in its own format, and records which version of the source it reflects.
		- The version is the source file's git commit. The downstream page is behind when the source file has a later commit, and `git diff` between the two commits is what changed. Nothing is added to the source page.
		- A person or an AI agent reads that diff and brings the downstream page in line. No converter is involved, so the two versions may differ in wording and layout. They may not differ in what they tell a reader to do.
		- The downstream page carries four properties, written `key: value` in YAML frontmatter or `key:: value` in Logseq:
			- `proxy-for` — the source file's address on its code forge, such as `https://github.com/<owner>/<repo>/blob/main/<path>`.
			- `proxy-source-commit` — the last commit to the source file that the page reflects.
			- `proxy-last-sync-date` — the day the source was last read.
			- `proxy-update-guide` — the address of this page, so whoever opens the downstream page finds these steps.
		- [[Logseq/Entity/Proxy/Downstream]] is the reference for the properties, and [[Logseq/Entity/Proxy/Downstream/Discussion]] gives the reasons.
	- ## Prerequisites
		- The downstream garden is a git repository of Markdown files.
		- The source page is in a git repository on a code forge, such as GitHub or GitLab, that you can clone.
		- git and Python 3.10 or later. [[mise]] is optional.
	- ## Steps
		- ### 1. Decide which garden is upstream for the page
			- Pick the garden where the page will be improved first. For a page you take from someone else's garden, theirs is upstream. For two gardens of your own, pick the one whose page is the more general: it should hold only what is true in both, and leave out what only one garden needs.
			- If both gardens already hold a version, move what is general into the upstream page first, and keep in the downstream page only its own format and its own additions.
		- ### 2. Put the two tasks in the downstream garden
			- Copy three files from this garden into the same paths in yours, and make the two tasks executable:
				- ~~~sh
				  d=mise-tasks/logseq/entity/proxy/downstream
				  mkdir -p $d/lib
				  for f in behind pin lib/proxies.py; do curl -fsSL https://raw.githubusercontent.com/codekiln/logseq-encode-garden/main/mise-tasks/logseq/entity/proxy/downstream/$f -o $d/$f; done
				  chmod +x $d/behind $d/pin
				  ~~~
			- With mise in the garden, they are now `mise run logseq:entity:proxy:downstream:behind` and `mise run logseq:entity:proxy:downstream:pin`. Without mise, run `python3 mise-tasks/logseq/entity/proxy/downstream/behind` and `.../pin` with the same arguments.
			- Read the files before you run them; they are short, and they use only git and Python's standard library. Commit them with the garden.
			- A Logseq garden that already proxies pages with [[Logseq/Entity/Proxy/Page/mise/Task/sync]] can proxy [[Logseq/Entity/Proxy/Downstream]] instead, and the sync brings the tasks with it.
		- ### 3. Write the downstream page
			- Write the page the way your garden writes that kind of page: its place, its name, its properties. Translate what the source says; do not paste it. A Logseq `key:: value` property becomes your garden's frontmatter key, a `[[Namespace/Page]]` link becomes your garden's own page for the same thing or the source's address, and nested bullets become your garden's headings and paragraphs.
			- Say near the top which page it follows, with a link, and that improvements go there first.
			- Put what your garden adds under headings that say so, such as `## Translation for this garden` and `## Local additions`.
			- A short page is fine: one paragraph on what the source holds and why your garden cares, and a link.
			- Add `proxy-for` with the source file's address on its default branch.
		- ### 4. Record the version it reflects
			- ~~~sh
			  mise run logseq:entity:proxy:downstream:pin 'path/to/the/page.md'
			  ~~~
			- This writes `proxy-source-commit`, `proxy-last-sync-date` and `proxy-update-guide`. Commit the page.
		- ### 5. Find out when a source has changed
			- ~~~sh
			  mise run logseq:entity:proxy:downstream:behind
			  ~~~
			- It prints one line per page that needs attention and exits 2 when there is one, 0 when every page is current. Run it whenever you like: at the start of a session in the garden, from a scheduled job, or from continuous integration. Ask your AI agent to run it each time it starts work in the garden.
		- ### 6. Catch a page up
			- First run `mise run logseq:entity:proxy:downstream:pin` with no page. It settles every page whose source has not changed since it was last read.
			- For each page still listed:
				- `behind`, or `unpinned` with source commits: run the command on its line, which prints what the source changed.
				- `pin-unknown`: the recorded commit is not on the source's branch, so read the whole source page against yours.
				- `source-missing`: the source was renamed or deleted. Find where it went with `git -C <clone> log --follow --name-status -- '<path>'`, correct `proxy-for`, and read the whole source page against yours.
			- Then, for one page:
				- 1. Say in a line each what the source now tells a reader that it did not before. A change of wording alone changes nothing in your page.
				- 2. Find where your page says the old thing, and change it to say the new thing in your garden's format.
				- 3. Leave the sections your page marks as its own. When the source's change contradicts one, keep yours and tell the garden's owner.
				- 4. A one-paragraph page changes only when the source's subject or scope changed.
				- 5. Record the new version: `mise run logseq:entity:proxy:downstream:pin 'path/to/the/page.md'`.
			- Run step 5 again; it exits 0 when every page is current. Commit the changes the way your garden takes changes.
		- ### 7. Improve the page upstream, not downstream
			- When you find something to improve that is true in both gardens, change the upstream page, then catch the downstream page up. If the upstream garden is someone else's, send them the change the way their garden takes changes, such as a pull request.
	- ## Troubleshooting
		- **Every page reads `not-cloned`.** The machine has [[ghq]], and ghq has no clone of the source. Clone it with `ghq get <address>`. Without ghq, the tasks keep their own clone under `~/.cache/garden-proxies/`.
		- **The clone fails.** The source repository is private, and git on this machine has no credentials for it. Clone it once by hand to check access.
		- **A page reads `not-versioned`.** `proxy-for` is not a file address of the form `https://<host>/<owner>/<repo>/blob/<branch>/<path>`. A page that follows something outside git, such as a wiki page, cannot be compared; read its source by hand.
		- **mise does not list the tasks.** The garden's mise configuration must read `mise-tasks/`, which is mise's default folder for file tasks. Running the files with `python3` works without it.
