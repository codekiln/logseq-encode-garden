tags:: [[Diataxis/Reference]], [[rulesync]], [[Claude Code]], [[Codex/CLI]], [[CursorAI/CLI]], [[GitHub/CoPilot/CLI]]
see-also:: [[rulesync/Decision/How-Far-a-Repo-May-Pre-Authorize-Itself]], [[Claude/Code/Settings]], [[AI/Coding/Idea/26/12/A-Thin-Cross-Harness-Layer-Over-the-Terminal-Fleet]]
date:: [[2026-12-27 Sun]]

- # Review and Merge Policy Across Harnesses Reference
	- ## Overview
		- How four agent harnesses let a repository or a user pre-approve, gate or refuse routine review and merge actions, what [[rulesync]] generates for each, and where the two fall short.
		- Scope: the actions an agent takes on codekiln's pull requests and push-to-main repos. Versions observed on 2026-12-27: rulesync 55.0.0, Claude Code 2.1.358, Codex CLI 0.180.0, cursor-agent 2026.12.23-045d656, Copilot CLI 1.0.129.
		- Serves [codekiln/dotfiles#983 Let each repo pre-authorize its own routine actions across every agent harness](https://github.com/codekiln/dotfiles/issues/983) and its proposal [codekiln/dotfiles#984 propose letting each repo pre-authorize its routine actions](https://github.com/codekiln/dotfiles/pull/984), which observed rulesync 52.0.0. The open call on how far a repo may grant itself is [[rulesync/Decision/How-Far-a-Repo-May-Pre-Authorize-Itself]]; this page decides nothing.
	- ## Structure
		- Core Components describes each harness's native mechanisms, then rulesync's two features that reach them: `permissions` and `hooks`.
		- The action table crosses harness with action. Each cell names the native mechanism, what rulesync 55.0.0 writes for it at project scope, and the gap.
		- "Observed" means run in a throwaway folder under `~/.cache` with a temporary config; "documented" means read from the tool's source or docs. No real settings file was edited.
	- ## Core Components
		- ### Claude Code
			- **Permission rules**: `permissions.allow` / `ask` / `deny` with `Bash(<pattern>)`, at user, project and managed scope.
			- **Matching, observed**: a compound command is split and each part is checked; `Bash(mise run *)` matches bare `mise run repo:sync`, and a deny `Bash(mise run repo:other *)` refuses bare `mise run repo:other`. A trailing ` *` matches zero or more further words.
			- **Trust, observed**: in `-p` mode Claude Code printed "Ignoring 1 permissions.allow entry from .claude/settings.json: this workspace has not been trusted" for a new folder. A project's allow rules apply only after its trust dialog is accepted.
			- **Auto mode**: the classifier's `autoMode` rules are read from user and managed settings only, so a repo cannot steer it; an exact `permissions.allow` rule is applied before the classifier.
			- **Hooks**: `PreToolUse` on matcher `Bash` can refuse or approve a call.
		- ### Codex CLI
			- **Exec policy rules**: `prefix_rule(pattern=[...], decision="allow"|"prompt"|"forbidden")` in `~/.codex/rules/*.rules` and a trusted project's `.codex/rules/`. A pattern is a list of leading words.
			- **Approval settings**: `approval_policy` and `approvals_reviewer` in `config.toml`. codekiln's user config sets `approval_policy = "on-request"`, `approvals_reviewer = "guardian_subagent"`, `sandbox_mode = "workspace-write"`.
			- **User rules today**: `~/.codex/rules/default.rules` holds `prefix_rule(pattern=["git", "push"], decision="allow")`, which allows every push, to `main` and with `--force` included.
			- **Hooks**: `PreToolUse` in `.codex/hooks.json`; a matcher of `[A-Za-z0-9_|]` is read as exact tool names.
		- ### Cursor CLI (`cursor-agent`)
			- **Permission rules**: `permissions.allow` / `deny` in `~/.cursor/cli-config.json` (or `$CURSOR_CONFIG_DIR/cli-config.json`, else `$XDG_CONFIG_HOME/cursor/`) and a project's `.cursor/cli.json`, with `Shell(<words>)`. There is no `ask` tier. `approvalMode` is `allowlist` in codekiln's config.
			- **Matching, observed**: the command is parsed into simple commands and every one must be approved. `Shell(mise run repo:sync)` approves `mise run repo:sync` and `mise run repo:sync -- extra`, and rejects `mise run repo:other`, `mise run repo:sync && mise run repo:other`, `mise run repo:sync; git init -q x` and `sh -c 'mise run repo:other'`. It matches as a word prefix, not as the bare executable.
			- **Star, observed**: `Shell(X *)` needs at least one word after `X`. `Shell(mise run repo:sync *)` alone rejects bare `mise run repo:sync`; a deny `Shell(mise run repo:other *)` refuses `mise run repo:other -- x` but lets bare `mise run repo:other` run when another rule allows it.
			- **Built-in approvals, observed**: with an empty allowlist, `touch <file>` and `mkdir <dir>` ran and `rm` did not; the chained `mise run repo:sync; touch f` and `mise run repo:sync $(touch f)` ran because each part was approved.
			- **User rules today**: codekiln's `cli-config.json` allows `Shell(gh)` and `Shell(git push)`, so every `gh` subcommand, `gh pr merge` included, and every push run unprompted.
			- **Other modes**: `--auto-review` (a server classifier runs safe calls and prompts for the rest), `--force` / `--yolo`, `--sandbox`, `--trust`.
			- **Trust, observed**: `--trust` writes a lasting marker for the launch folder only, `~/.cursor/projects/<path with punctuation as ->/.workspace-trusted`, which covers every folder below it. It enables the project's hooks but leaves MCP servers to their own approval prompt. The dotfiles pass it only for a folder inside a root codekiln approved ([codekiln/dotfiles#1118](https://github.com/codekiln/dotfiles/pull/1118)).
			- **Hooks**: `beforeShellExecution` and `preToolUse` in `.cursor/hooks.json`. The shell tool is named `Shell`; observed, a `preToolUse` hook with matcher `Bash` did not fire and one with matcher `Shell` did.
		- ### Copilot CLI
			- **Permission rules**: none a repo or user file can author for shell commands. `permissions.allow` / `ask` / `deny` are read only from MDM/enterprise managed settings; session approvals are machine-written to `~/.copilot/permissions-config.json` (rulesync's `copilotcli-permissions.ts`).
			- **Per invocation**: `--allow-tool 'shell(<cmd>)'` and `--deny-tool 'shell(<cmd>)'`.
			- **Hooks**: `preToolUse` in a repo's `.github/hooks/*.json` and `~/.copilot/hooks`; the shell tool's matcher is `bash`. A JSON reply or an unexpected non-zero exit denies.
		- ### rulesync `permissions` feature
			- Input: `.rulesync/permissions.jsonc`, `permission.bash` keys mapped to `allow`, `ask` or `deny`.
			- Output for `{"mise run repo:sync": "allow", "gh pr merge *": "ask", "git push origin main": "deny", "git push --force *": "deny"}`, observed:
				- `claudecode`: `.claude/settings.json` with all three tiers, text unchanged inside `Bash(...)`.
				- `codexcli`: `.codex/rules/rulesync.rules` with `prefix_rule`s (`*` dropped, `ask` → `prompt`, `deny` → `forbidden`), and also `.codex/config.toml` with `default_permissions = "rulesync"`, `approval_policy = "on-request"`, `approvals_reviewer = "auto_review"` and a `[permissions.rulesync]` profile. Overrides can change these values; no option leaves `config.toml` unwritten.
				- `cursor`: `.cursor/cli.json` with allow and deny, text unchanged inside `Shell(...)`; the `ask` entry is skipped with the warning "Cursor CLI permissions do not support the "ask" action".
				- `copilotcli`: no file.
		- ### rulesync `hooks` feature
			- Input: `.rulesync/hooks.json(c)`, canonical events such as `preToolUse`, with optional per-target blocks (`"cursor": {"hooks": {...}}`) that replace the shared events they name.
			- Output, observed: one shared `preToolUse` entry is written to `.claude/settings.json`, `.codex/hooks.json`, `.cursor/hooks.json` and `.github/hooks/copilotcli-hooks.json`.
			- The `matcher` text is copied unchanged, so one shared matcher cannot name the shell tool in every harness (`Bash`, `Shell`, `bash`). The dotfiles' global `hooks.jsonc` already handles this with per-target blocks: `copilotcli` uses matcher `bash`, `cursor` uses `beforeShellExecution`. Its PR title check is the precedent for one gate script run by all four harnesses.
	- ## Action table
		- Cells read: native mechanism / what rulesync 55.0.0 writes at project scope / gap. "Gate" means a hook that refuses unless a condition holds.
		- | Action | Claude Code | Codex CLI | Cursor CLI | Copilot CLI |
		  |---|---|---|---|---|
		  | `mise run repo:sync` in a push-to-main repo ([#984](https://github.com/codekiln/dotfiles/pull/984)) | allow rule after trust / written / none | `prefix_rule` / written with a `config.toml` profile and approval policy / held for that reason | `Shell(mise run repo:sync)` / written / none: word-prefix match observed, extra arguments accepted | `--allow-tool` per run / nothing / no repo surface |
		  | Push a working branch (`git push -u origin <branch>`) | allow `Bash(git push -u origin *)` / written / a pattern cannot tell a working branch from `main` | `prefix_rule` / written, same `config.toml` cost / user rule already allows every push | `Shell(git push)` / written / user rule already allows every push | `--allow-tool` / nothing / no repo surface |
		  | Refuse a push to `main` or a force-push in a pull-request repo | deny rule / written / none | `forbidden` rule / written, same cost / none in the rule; the cost is the `config.toml` it brings | deny `Shell(...)` / written / a `X *` deny misses bare `X` (`git push --force` with no further word) | hook gate / written via `hooks` / matcher must be `bash` |
		  | Open a pull request (`gh pr create`) | allow rule / written / none; PR title check hook gates it | `prefix_rule` / written, same cost / none | user `Shell(gh)` allows it / written / PR title check gates it via `beforeShellExecution` | per run / nothing / PR title check gates it via hook |
		  | Comment as `AI (<who>): ` (`gh pr comment`) | allow rule / written / a pattern cannot check the prefix; a hook can | `prefix_rule` / written, same cost / same | user `Shell(gh)` allows it / written / same | per run / nothing / hook can check the prefix |
		  | Merge after `check-pr-ready` prints `READY` (`gh pr merge --squash --delete-branch`) | `ask` or allow rule / written / a pattern cannot see `READY`; only a gate hook can | `prompt` / written, same cost / same | no `ask` tier; user `Shell(gh)` already runs it unprompted / `ask` skipped / unguarded today | per run / nothing / gate hook only |
		  | Remove own worktree after merge | allow rules in the user permissions file / written at user scope / none | user rules (`codex-worktree-removal-permissions`) / not via rulesync / none | none authored / written if added / not covered | per run / nothing / no surface |
	- ## Technical Details
		- ### Gaps observed
			- **Cursor star translation**: rulesync writes a `X *` key unchanged into `Shell(X *)`. Claude Code reads it as "X, with or without more words"; Cursor reads it as "X followed by at least one word". A deny so written leaves bare `X` allowed in Cursor. Writing both `Shell(X)` and `Shell(X *)` would match Claude Code's meaning. Upstream: [dyoshikawa/rulesync](https://github.com/dyoshikawa/rulesync), not yet filed.
			- **Cursor `ask`**: no tier exists; rulesync skips it with a warning, so an `ask` for merge becomes no rule at all, and a broader allow such as `Shell(gh)` decides.
			- **Codex rules-only mode**: rulesync cannot write `.codex/rules/` without `config.toml`, as [codekiln/dotfiles#984](https://github.com/codekiln/dotfiles/pull/984) records for 52.0.0; unchanged in 55.0.0.
			- **Copilot CLI shell approvals**: no repo or user file surface; only hooks and per-run flags.
			- **Hook matchers**: copied unchanged; per-target blocks are required for Cursor and Copilot CLI.
			- **Conditions a pattern cannot express**: "after `check-pr-ready` prints `READY`", "a working branch, not `main`", "a comment starting `AI (`". In all four harnesses these need a gate hook, which rulesync's `hooks` feature can deliver to all four.
		- ### Method
			- Cursor: `CURSOR_CONFIG_DIR` pointed at a copy of `cli-config.json` with empty permissions; a throwaway git repo with `mise` tasks `repo:sync` and `repo:other` that each touch a marker file; `cursor-agent -p --trust --output-format stream-json`; each case read from the shell tool's `success`, `rejected` or `permissionDenied` result and the marker files.
			- Claude Code: the same folder, `claude -p --setting-sources project --settings <temp file> --permission-mode default`.
			- rulesync: `rulesync generate` in a scratch repo with targets `claudecode`, `codexcli`, `cursor`, `copilotcli`, `copilot` and features `permissions`, `hooks`; the translators read from the installed package's source maps.
