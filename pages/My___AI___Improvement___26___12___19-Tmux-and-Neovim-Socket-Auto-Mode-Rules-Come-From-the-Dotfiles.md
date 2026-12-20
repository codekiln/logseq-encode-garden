logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-19 Sat]]
week:: 2026-W51

- ## What changed
	- Claude Code agents may read tmux panes, open windows with flags only, run my `mise run tmux:*` tasks and show me a file through `nvim --server --remote` without asking. Auto mode judges a command wrapped in `tmux new-window`, `split-window`, `respawn-pane` or `run-shell` as if the agent ran it directly, and judges `--remote-send` by its keys.
	- Agents can't send keys into a pane they didn't create, kill a window they didn't create, end the tmux server or a session, or start an agent with its checks off, through tmux or any other route.
	- The rules come from my dotfiles on every machine, each with its reason. Each machine keeps its own auto mode `environment` lines.
- ## Why
	- On 2026-12-19, relayed to dot-manager by a logseq-gardener worker, I said: "ok, let's set it up like that, but record why in the dotfiles. i think that we shouldn't do this kind of thing on a computer by computer basis, so it should be a dotfiles change that will propagate to my others and then if it's a problem we should change it in a principled way." I confirmed the rules in dot-manager's pane at 19:12.
	- Opening windows is how managers start workers, so a refusal there breaks the setup. The real risks are a command that runs where auto mode's per-command check can't see it, and a keystroke into a pane I'm typing in.
- ## Where it lives
	- [codekiln/dotfiles#802 · Generate tmux and Neovim socket auto mode rules from the dotfiles](https://github.com/codekiln/dotfiles/pull/802) adds the pattern rules and the `autoMode` rules to the global rulesync source, with the reasons beside them.
	- [codekiln/dotfiles#798 · Manage auto-mode rules for tmux windows, send-keys and nvim --server from the dotfiles](https://github.com/codekiln/dotfiles/issues/798) holds the rules as I confirmed them.
	- [[My/AI/Rule/Tmux/Window/Max-One-Neovim]] and [[My/AI/Rule/Main-Manager-Wakes-the-Fleet]] state the Neovim socket route and the message-instead-of-keystroke rule these permissions enforce.
- ## How it is checked
	- `test/global-rulesync-claude-settings.sh` in the dotfiles generates the settings into a scratch home. It checks that the auto mode lists start with `"$defaults"` and that a machine's `environment` lines survive. It also checks that the tmux allows and denials are written and that `tmux new-window` has no pattern allow.
	- Whether the classifier follows the auto mode sentences has no mechanical check yet.
