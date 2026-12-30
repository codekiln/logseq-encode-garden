logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-29 20:02 EST
asked-by:: `key-links-on-main`, for `encode-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Run-Page-Names-and-Identity-Guard-in-CI")`
date:: [[2026-12-29 Tue]]
see-also:: [[lefthook]], [[Logseq/mise/Task/check-page-names]], [[secretlint]], [[GitHub/Action]]

- # How should CI run my page-names check and my identity guard, which need private code or private patterns?
	- ## Situation
		- This garden runs ten checks in [[lefthook]] before each commit. A rebase, a commit made with `--no-verify` and a merge on GitHub all skip them. On 2026-12-28 a page that broke the Key links rule reached `main` that way, and branches that merged `main` then failed on it.
		- My agents closed that gap for the checks this garden holds. [PR #1081 · Key links check holds on merges and in CI](https://github.com/codekiln/logseq-encode-garden/pull/1081) and [PR #1084 · new-page checks hold on merges and in CI](https://github.com/codekiln/logseq-encode-garden/pull/1084) run the Key links, idea-subject and My/Pref audience checks in CI on every pull request. Each command in `lefthook.yml` now says in a `# CI:` comment where CI runs it, or why it can't.
		- Two checks still run only before a commit. Each is marked `# CI: none yet` in `lefthook.yml`:
			- `logseq-page-names` runs [[Logseq/mise/Task/check-page-names]], which fails on a new page whose name has a space or a `%` escape. The check is a global mise task in my private [[Person/codekiln/GitHub/dotfiles]], shared by this garden, logseq-garden and [[Person/codekiln/GitHub/logseq-gardener]]. [dotfiles PR #1210 · check-page-names judges only the pages a merge adds](https://github.com/codekiln/dotfiles/pull/1210) gave it a `--base` option, so CI could run it if CI could read it.
			- `identity-guard` runs `secrets:scan`, which uses [[secretlint]] with patterns for my personal and employer identifiers. The patterns come from my private graph and my machine's username, and this garden is public.
	- ## Complication
		- CI on this public repository can read neither check's inputs without a credential: a token that can read my private dotfiles, or my identifier patterns stored as a repository secret. Handing either to GitHub Actions is codekiln's call, because it puts private code or the list of identifiers codekiln guards in a place a workflow on a public repository can reach.
		- Each check also has an option with no credential, listed below.
	- ## Question
		- For each of the two checks, which way should CI run it, if at all?
	- ## Recommendation
		- **Page names: move the check to logseq-gardener.** logseq-gardener is public and is already where my Logseq tooling lives, and the check holds nothing private: two patterns on a file name. This garden's CI checks out logseq-gardener with no token and runs the check with `--base`. My dotfiles' global task becomes a short wrapper that runs logseq-gardener's copy, so the rule is written in one place for every garden.
		- **Identity guard: a repository secret.** I already keep `SET_LEAK_NAMES` as a secret in this repository so CI can check Ableton files for my username, and this is the same kind of list. GitHub masks a secret in logs and doesn't pass it to a workflow that a pull request from a fork starts. What the scan would print on a hit is a line already in the pull request's public diff.
	- ## Options
		- ### Page names
			- **Move the check to logseq-gardener.** Public, no credential. The dotfiles task depends on a logseq-gardener checkout under ghq, which every machine with my gardens already has. One more repository to change when the rule changes. Reply: `gardener`.
			- **Copy the check into this garden.** No credential and no new dependency. Two copies of the rule, which disagree once one changes and the other doesn't; logseq-garden and logseq-gardener still check only before a commit. Reply: `copy`.
			- **A read-only token for my dotfiles, stored as a secret here.** CI runs the dotfiles task itself, so there is one copy. A token that reads all of my private dotfiles sits in a public repository's settings, and every workflow file in it can use it. Reply: `token`.
			- **Leave it local.** Nothing changes; a rebase or a GitHub merge can still land a badly named page, and the next agent to notice runs `--report`. Reply: `local`.
		- ### Identity guard
			- **Store the patterns as a repository secret.** CI scans each pull request's files before it merges. GitHub holds my list of identifiers; when a pattern changes in my private graph, the secret has to be updated too. Reply: `secret`.
			- **Leave it local.** No identifiers leave my machine. A commit that skips the hook can publish an identifier, which only a later scan on my machine would catch. Reply: `local`.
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
