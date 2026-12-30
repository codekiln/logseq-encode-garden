logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-29 20:25 EST
asked-by:: `key-links-on-main`, for `encode-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Run-Page-Names-and-Identity-Guard-in-CI")`
date:: [[2026-12-29 Tue]]
see-also:: [[lefthook]], [[Logseq/mise/Task/check-page-names]], [[secretlint]], [[GitHub/Action]], [[check-pr-ready/Glossary]]

- # How should a CI job run my page-names hook and my identity-guard hook, which need private code or private patterns?
	- ## Situation
		- This garden has ten [[lefthook]] pre-commit hooks: programs lefthook runs on the staged files before each commit, listed in `lefthook.yml`. A rebase, a commit made with `--no-verify` and a merge on GitHub all skip them. On 2026-12-28 a page that broke the Key links rule reached `main` that way, and branches that merged `main` then failed on it.
		- My agents closed that hole for the hooks whose code this garden holds, by running the same commands as CI jobs: GitHub Actions jobs that run on every pull request, from a workflow file under `.github/workflows/`. [PR #1081 · Key links check holds on merges and in CI](https://github.com/codekiln/logseq-encode-garden/pull/1081) and [PR #1084 · new-page checks hold on merges and in CI](https://github.com/codekiln/logseq-encode-garden/pull/1084) added the `pages` job, which runs the Key links, idea-subject and My/Pref audience hooks' commands over what a pull request adds. Each command in `lefthook.yml` now says in a `# CI:` comment which CI job runs it, or why none can.
		- These hooks are not PR readiness rules. A readiness rule is one `expect` line in check-pr-ready's test file in my dotfiles. A CI job reaches check-pr-ready through its readiness rule that a red or running result on the pull request is a to-do, so a pull request that fails one of these CI jobs isn't ready. [[check-pr-ready/Glossary]] defines all three names.
		- Two pre-commit hooks still have no CI job. Each is marked `# CI: none yet` in `lefthook.yml`:
			- `logseq-page-names` runs [[Logseq/mise/Task/check-page-names]], which fails on a new page whose name has a space or a `%` escape. That task is a global mise task in my private [[Person/codekiln/GitHub/dotfiles]], shared by this garden, logseq-garden and [[Person/codekiln/GitHub/logseq-gardener]]. [dotfiles PR #1210 · check-page-names judges only the pages a merge adds](https://github.com/codekiln/dotfiles/pull/1210) gave it a `--base` option, so a CI job could run it over a pull request if the CI job could read it.
			- `identity-guard` runs `secrets:scan`, which uses [[secretlint]] with patterns for my personal and employer identifiers. The patterns come from my private graph and my machine's username, and this garden is public.
	- ## Complication
		- A CI job on this public repository can read neither hook's inputs without a credential: a token that can read my private dotfiles, or my identifier patterns stored as a repository secret. Handing either to GitHub Actions is codekiln's call, because it puts private code, or the list of identifiers codekiln guards, where any workflow file in a public repository can reach it.
		- Each hook also has an option with no credential, listed below.
	- ## Question
		- For each of the two pre-commit hooks, how should a CI job run its command, if at all?
	- ## Recommendation
		- **Page names: move `check-page-names` to logseq-gardener.** logseq-gardener is public and already holds my Logseq tooling, and the task holds nothing private: two patterns on a file name. This garden's `pages` CI job checks out logseq-gardener with no token and runs the task with `--base`. My dotfiles' global task becomes a short wrapper that runs logseq-gardener's copy, so the rule is written in one place for every garden.
		- **Identity guard: store the patterns as a repository secret.** I already keep `SET_LEAK_NAMES` as a secret in this repository so the `ableton-project.yml` CI job can look for my username in Ableton files, and this is the same kind of list. GitHub masks a secret in logs and doesn't pass it to a workflow that a pull request from a fork starts. What `secrets:scan` would print on a hit is a line already in the pull request's public diff.
	- ## Options
		- ### Page names
			- **Move `check-page-names` to logseq-gardener.** Public, no credential. The dotfiles task depends on a logseq-gardener clone under ghq, which every machine with my gardens already has. One more repository to change when the rule changes. Reply: `gardener`.
			- **Copy `check-page-names` into this garden.** No credential and no new dependency. Two copies of the rule, which disagree once one changes and the other doesn't; logseq-garden and logseq-gardener still catch a badly named page only in the pre-commit hook. Reply: `copy`.
			- **A read-only token for my dotfiles, stored as a secret here.** The CI job runs the dotfiles task itself, so there is one copy. A token that reads all of my private dotfiles sits in a public repository's settings, and every workflow file in it can use it. Reply: `token`.
			- **Leave it in the pre-commit hook only.** Nothing changes; a rebase or a GitHub merge can still land a badly named page, and the next agent to notice runs `check-page-names --report`. Reply: `local`.
		- ### Identity guard
			- **Store the patterns as a repository secret.** A CI job runs `secrets:scan` on each pull request's files before it merges. GitHub holds my list of identifiers; when a pattern changes in my private graph, the secret has to be updated too. Reply: `secret`.
			- **Leave it in the pre-commit hook only.** No identifiers leave my machine. A commit that skips the hook can publish an identifier, which only a later `secrets:scan` on my machine would find. Reply: `local`.
	- ## Evidence
		- `lefthook.yml` in this garden: each `# CI:` comment, and the two `none yet` reasons.
		- [.github/workflows/ableton-project.yml](https://github.com/codekiln/logseq-encode-garden/blob/main/.github/workflows/ableton-project.yml) reads `SET_LEAK_NAMES` from a repository secret today.
		- [GitHub's documentation on using secrets in GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions): secrets are masked in logs and are not passed to workflows triggered by a pull request from a fork.
		- Repository visibility on 2026-12-29: logseq-encode-garden and logseq-gardener are public; dotfiles and logseq-garden are private.
	- ## My Decision
		- **Choice:**
		- **Reason:**
	- ## Outcome
		-
