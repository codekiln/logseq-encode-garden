logseq-entity:: [[Logseq/Entity/Mise/Task]]
task-owner:: [[Person/codekiln/GitHub/dotfiles]]
task-config-root:: chezmoi/dot_config/mise
task-name:: logseq:check-page-names
source-link:: https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/mise/tasks/logseq/executable_check-page-names
see-also:: [[My/Principle/Referential-Transparency]], [[Logseq/mise/Task/fix-wikilink-labels]], [[lefthook]]

- # Check Page Names
	- Fails a commit that adds a page or journal whose file name has a space or a `%` escape, the two things Logseq writes into a file name when a page breaks [[My/Principle/Referential-Transparency]]. It prints a suggested name with hyphens in place of spaces and the encoded characters dropped, keeping case.
	- ## Invocation
		- Runs as a global task from the root of a garden repository.
			- ~~~sh
			  mise run logseq:check-page-names                      # every staged addition
			  mise run logseq:check-page-names pages/A.md pages/B.md # these files, if staged as additions
			  mise run logseq:check-page-names --report             # every page that breaks the rule, by namespace
			  ~~~
		- Each garden's `lefthook.yml` runs it on staged Markdown:
			- ~~~yaml
			  pre-commit:
			    commands:
			      logseq-page-names:
			        glob: "*.md"
			        run: mise run logseq:check-page-names {staged_files}
			  ~~~
	- ## Scope
		- Checks only files git reports as added, in a `pages/` or `journals/` directory with `logseq/config.edn` above it. An edit or a rename of an existing page passes, so existing pages never block a commit.
		- There is no list of names to allow. A page that can't follow the rule is committed by codekiln with `LEFTHOOK_EXCLUDE=logseq-page-names git commit`, with the reason in the commit message.
	- ## Output
		- Prints `path: page name has a space or a % escape; try Suggested-Name.md` for each new page that breaks the rule, and exits 1. The suggestion is a starting point: `G%23` suggests `G`, where the right name is `G-sharp`. Renaming the file also means updating the links to the page.
		- `--report` prints each namespace with a count, the page names under it, and a total, and exits 0.
	- ## Source and help
		- ~~~sh
		  mise run logseq:check-page-names --help
		  ~~~
