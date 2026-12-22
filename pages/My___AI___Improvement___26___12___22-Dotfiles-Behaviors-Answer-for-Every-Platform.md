logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- An agent that changes my dotfiles designs the change for every supported platform, macOS, Omarchy, WSL, a Codespace and other Linux, unless I name one, and each OpenSpec spec says in a `Requirement: Platforms` how its behavior works on each platform or why it doesn't. The class: a behavior built for one platform, with nothing asking what happens on the others.
- ## Why
	- The timers that close finished workers' windows shipped as systemd units, which run only on Omarchy. On 2026-12-22 I said: "I definitely did not request that that be Linux specific. I think an agent was shortcutting the request by making it Linux specific. It goes against my principle of DRY. ... I wonder how we can make a paved path. So that agents get some kind of like deterministic feedback if they haven't made a plan for each supported platform."
	- The rule is [[My/AI/Rule/Build-Dotfiles-Behaviors-for-Every-Platform]].
- ## Where it lives
	- [codekiln/dotfiles#998 check that each behavior says how it works on every platform](https://github.com/codekiln/dotfiles/pull/998) adds the platforms list, the check, its baseline, the backfill of the 26 platform-guarded specs, the `specs` rule in `openspec/config.yaml` and a path-scoped RuleSync rule.
	- [codekiln/dotfiles#1000 run the proxy check on Omarchy too](https://github.com/codekiln/dotfiles/pull/1000) counts every LaunchAgent plist and systemd unit as a platform guard, after a macOS-only schedule slipped past the first version, and adds the Omarchy timer for that schedule.
	- [[My/AI/Rule/Build-Dotfiles-Behaviors-for-Every-Platform]] holds the rule every harness reads.
	- Behaviors still missing on a platform are tracked in [codekiln/dotfiles#992](https://github.com/codekiln/dotfiles/issues/992) and #993 to #997.
- ## How it is checked
	- `scripts/openspec-platforms-check` runs in `mise run openspec:validate` and the pre-commit hook. It fails when a spec or a change's new capability lacks a complete `Requirement: Platforms`, when a platform guard names no spec that carries one, and when a name is added to the shrink-only baseline. `test/openspec-platforms-check.sh` covers each finding.
