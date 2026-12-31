logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- I use repository and software project pages to find the source code and open the software itself.
- ## Complication
	- Today I asked that project and GitHub links appear prominently at the top of the page. Fixing individual pages alone would leave the next page subject to the same problem.
- ## Question
	- How can I find the source code or website immediately on any repository or software project page?
- ## Answer
	- The Repo and Software Project entity definitions specify the top-of-page links. Agents check the type and the links when they tend an existing or new page. Each distinct, verified link appears once, before the description, with a label that says where it goes.
	- For a project inside a shared repository, agents link its source directory or branch. The same convention covers a project with only a repository, a separate live app, a demo or documentation.
- ## Where it lives
	- [Encode Garden PR #1121: Prominent links on repository and software project pages](https://github.com/codekiln/logseq-encode-garden/pull/1121) updates [[Logseq/Entity/Repo]] and [[Logseq/Entity/Software/Project]].
- ## How it is checked
	- The definitions cover repository-only and separate-site cases, shared repositories and unknown addresses. The garden does not yet run a test for top-of-page links on every instance.
