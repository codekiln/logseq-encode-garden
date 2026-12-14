alias:: [[workflow]]
see-also:: [[GitHub/Auth/OAuth/Scope]], [[GitHub/CLI]], [[GitHub/Action]]

- # workflow
	- **Official description:** Grants the ability to add and update GitHub Actions workflow files. Workflow files can be committed without this scope if the same file (same path and contents) already exists on another branch in the same repository. Workflow runs may expose `GITHUB_TOKEN` with a different permission set.
	- **gh CLI**
		- **Request:** `gh auth refresh -h github.com -s workflow`
		- **gh minimum:** no
	- **Typical triggers:**
		- Push or commit changes under `.github/workflows/` when using [[GitHub/CLI]] or git over HTTPS with credentials from `gh auth login`
		- API or CLI operations that create or update workflow YAML without an existing identical file on another branch
		- Error messages asking for the `workflow` scope when publishing Actions definitions
	- **Related:** [[GitHub/Action]], [[GitHub/CLI/EnvVar/GH_TOKEN]], [[GitHub/Auth/OAuth]]
	- ## Account-wide, not per repository
		- An OAuth token from `gh auth login` (prefix `gho_`) carries its scopes to every repository the account can push to, organization repositories included unless the organization restricts the GitHub CLI OAuth app. `workflow` can't be granted for a single repository.
		- With `workflow`, anything that can run `gh` as the account, every agent session included, can add or change workflows in any of those repositories: read their Actions secrets, add triggers such as `pull_request_target`, or raise the `permissions:` of `GITHUB_TOKEN`.
		- [[GitHub/Auth/OAuth/Scope/repo]] already allows pushing code that existing workflows run, so `workflow` mostly removes the guard on the CI definitions themselves.
	- ## Which protocols need it
		- Only requests authenticated with the OAuth token: git over HTTPS with `gh` as the credential helper, and `gh` API calls.
		- Git over SSH authenticates with an SSH key, and OAuth scopes don't apply to it, so an SSH push can change `.github/workflows/` without this scope.
		- An edit in the GitHub web editor uses the browser session, not the token.
	- ## Landing one workflow change without keeping the scope
		- Push over SSH.
		- Edit the workflow file in the web editor on a new branch and open a pull request from it. Later HTTPS pushes to that branch that don't change `.github/workflows/` work without the scope.
		- Grant it briefly with `gh auth refresh -h github.com -s workflow`, push, then remove it with `gh auth refresh -h github.com -r workflow`. `workflow` isn't one of the gh minimum scopes, so it can be removed.
		- A [[GitHub/Auth/Personal/Fine-Grained]] token limited to one repository, with Contents and Workflows set to read and write, handed to `gh` as [[GitHub/CLI/EnvVar/GH_TOKEN]].
		- Met on [[2026-12-14 Mon]], when GitHub refused an agent's HTTPS push of a CI job to logseq-gardener: [issue #1007](https://github.com/codekiln/logseq-gardener/issues/1007).
