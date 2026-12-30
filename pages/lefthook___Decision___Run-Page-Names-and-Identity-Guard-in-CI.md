logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: decided
datetime-last-updated-by-ai:: 2026-12-29 21:58 EST
asked-by:: `key-links-on-main`, for `encode-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Run-Page-Names-and-Identity-Guard-in-CI")`
date:: [[2026-12-29 Tue]]
decided:: [[2026-12-29 Tue]]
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
		- **Choice:** page names `gardener`, as a reusable GitHub Action every repo with a Logseq graph can use; identity guard `secret`, with one source for the list that updates every repo that uses it.
		- **Reason:** in codekiln's comments on the options, 2026-12-29:
			- On page names: "I suppose this is the best - but it's probably best as a reusable github action I can pull in all of my repos that have logseq."
			- On the identity guard: "this is fine, but we need a consistent way to do the same thing elsewhere (in other repos) - basically, we need a system whereby if that list changes, we will update downstream repos. maybe it could be a user-based environment variable, if such a thing is possible in github."
	- ## Can my personal account hold one secret that all my repos read?
		- No. GitHub Actions keeps secrets and variables at three levels: an organization, a repository, and an environment inside a repository. A personal account has none of its own. The only secrets a personal account holds are for Codespaces, and GitHub puts those in the terminal of a codespace, never in an Actions workflow.
			- [GitHub Docs · Secrets](https://docs.github.com/en/actions/concepts/security/secrets): "Secrets allow you to store sensitive information in your organization, repository, or repository environments."
			- [GitHub Docs · Variables](https://docs.github.com/en/actions/concepts/workflows-and-actions/variables): "you can define it at the organization, repository, or environment level."
			- [GitHub Docs · Managing your account-specific secrets for GitHub Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces): account secrets are ones "you want to use in your codespaces", and [gh secret set](https://cli.github.com/manual/gh_secret_set) describes them as "available to Codespaces for your user".
		- Six repos run the identity guard in a pre-commit hook today: dotfiles and escaps (private), clilint, gitpa and this garden (public) under my account, and albion-house/playing-valheim (private) under albion-house.
		- Two things can hold one list for all of them:
			- **An organization secret in albion-house.** I set it once and name the repos that may read it; changing it changes it for all of them. It costs two things. Every repo that reads it has to move into albion-house, which changes its URL and this garden's published site address. And albion-house is on GitHub Free, where "Organization-level secrets and variables are not accessible by private repositories" ([GitHub Docs · Using secrets in GitHub Actions](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)), so dotfiles, escaps and playing-valheim would need a paid plan to read it.
			- **A sync task in my dotfiles.** The list stays in my private graph. When it changes, a mise task runs `gh secret set` for each repo on its list of repos that run the identity guard, so every repo gets the new copy. It costs nothing, and every repo stays where it is. Each repo still holds its own copy of the secret, so a repo that starts running the identity guard has to be added to the task's list, and a change waits until the task runs on my machine. A list of patterns fits well inside GitHub's limit of 48 KB a secret ([GitHub Docs · Secrets reference](https://docs.github.com/en/actions/reference/security/secrets)).
		- dotfiles-manager builds the sync task, because it works for every repo where it is today, private ones included. Moving repos into albion-house is under Open Questions.
	- ## Open Questions
		- Do I want my repos in albion-house, so one organization secret replaces the sync task? Moving changes each repo's URL and this garden's site address, and the three private repos would need a paid plan to read the secret. Until I answer `org`, dotfiles-manager builds the sync task.
			- Answered 2026-12-29, not `org`: "albion house is just for specific collaborations with joel, mostly around gaming." The dotfiles sync task stands.
	- ## Outcome
		- 2026-12-29: the owning managers are building it.
			- gardener-manager puts `check-page-names` in [[Person/codekiln/GitHub/logseq-gardener]] as a composite GitHub Action that any repo with a Logseq graph calls with `--base`, and the dotfiles' global task becomes a wrapper around it. Tracked in [logseq-gardener#1943 · Check a pull request's new page names with a reusable GitHub Action](https://github.com/codekiln/logseq-gardener/issues/1943). A composite action is a step inside a job, so this garden's `pages` CI job adds it next to its other checks; a reusable workflow would be a separate job of its own.
			- dotfiles-manager keeps one source for the identity-guard list and builds the sync task that pushes it to every repo running the identity guard when the list changes. Then this garden's CI runs `secrets:scan` with it.
		- 2026-12-29: both pre-commit hooks now have a CI job.
			- Page names: [logseq-gardener#1946 · check a pull request's new page names with a GitHub Action](https://github.com/codekiln/logseq-gardener/pull/1946) added the `check-page-names` action, released in logseq-gardener v0.0.241. This garden's `pages` CI job in `pre-commit-hooks.yml` runs it after checkout, added in [encode-garden#1094 · check new page names with logseq-gardener's action](https://github.com/codekiln/logseq-encode-garden/pull/1094). The `logseq-page-names` pre-commit hook's `# CI:` comment in `lefthook.yml` names that job.
			- Identity guard: [dotfiles#1218 · sync the identity-guard list to each repo's CI secret](https://github.com/codekiln/dotfiles/pull/1218) added the `secrets:ci:sync` task, which pushes the secretlint config to each repo that runs the identity guard, and the hook that runs it when the list changes. [encode-garden#1092 · identity-guard CI job](https://github.com/codekiln/logseq-encode-garden/pull/1092) added the `scan` CI job in `identity-guard.yml`, which runs `secrets:scan` on each pull request's changed files with that secret.
