logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: decided
asked-by:: `omarchy-config-layering` worker under `encode-helper` in [[Claude Code]]
date:: [[2026-12-18 Fri]]
see-also:: [[Omarchy/Incident/26/12/Dotfiles-Handle-Omarchy-Configs-Six-Ways]], [[Omarchy/Q/How-should-my-dotfiles-fit-Omarchy]]

- # On [[Omarchy]], should [[tmux]] and [[git]] start from Omarchy's settings with mine on top, or stay the same file as on my Mac?
	- ## Why it's mine
		- A Claude Code worker asks. It builds the dotfiles change `layer-dotfiles-over-omarchy-configs` for [dotfiles issue 692, One way to layer my dotfiles over Omarchy's shipped configs](https://github.com/codekiln/dotfiles/issues/692), under the managing session `encode-helper`.
		- The answer changes which keys work in every tmux pane I type in on Omarchy, and how Git behaves there. Whether my tmux and Git should feel the same on every machine or fit Omarchy is a matter of taste only I can judge. The root cause analysis also found that the last time this call was mine, an agent made it silently: [[Omarchy/Incident/26/12/Dotfiles-Handle-Omarchy-Configs-Six-Ways]].
	- ## Situation
		- The change makes one technique the default for every config Omarchy ships: Omarchy's file stays, and one line at its end loads the dotfiles' own file, so my settings win and the settings I never stated keep Omarchy's value. [[Ghostty]] goes first.
		- Today, on Omarchy, my dotfiles replace `~/.config/tmux/tmux.conf` and `~/.config/git/config` outright with the Mac's files. Omarchy's copies sit beside them as `tmux.conf.omarchy` and `config.omarchy`.
	- ## Complication
		- Layering tmux and Git would bring every Omarchy setting my files don't state onto Omarchy alone, so the two machines would drift apart wherever my files say nothing.
		- Two of Omarchy's tmux settings clash with things I rely on. `base-index 1` numbers windows from 1, but my managing agents live in window 0, and `tmux:check-managers` fails when window 0 is missing. The `C-Space` prefix takes Ctrl+Space before Neovim sees it, and LazyVim maps Ctrl+Space to treesitter incremental selection.
		- Keeping them replaced puts them on the exception list with Neovim, lazygit and herdr, and Omarchy's own fixes to these files stop reaching me, such as migration `1781587663`, which adds an OSC 52 clipboard line to `tmux.conf`.
	- ## Question
		- Layer tmux and Git over Omarchy's files, layer only Git, or keep both identical to the Mac?
	- ## Recommendation
		- Layer both, and have the dotfiles' tmux file put back the two settings that clash: `base-index 0` and `pane-base-index 0`, plus `prefix C-b` with `prefix2` unset.
		- It is the one technique, with no exceptions beyond the ones that have no include directive, and Omarchy's updates keep reaching me. Git costs nothing: every Omarchy setting it would add is one I would choose anyway, and its aliases are already mine. For tmux, the clashes are known and four lines fix them. The rest is Omarchy's look and extra Alt keys, which I can try out and unbind later.
	- ## Options
		- Layer tmux and Git, with the dotfiles restating the clashing tmux settings. **Recommended.** Reply `layer`.
			- tmux on Omarchy gains Omarchy's status bar at the top with its theme colours, `history-limit 50000`, `renumber-windows on`, `detach-on-destroy off`, `escape-time 10`, the OSC 52 clipboard line, and these root-table keys that need no prefix: Alt+Enter and Alt+Shift+Enter split a pane, Alt+Escape kills it, Ctrl+Alt+arrows move between panes, Ctrl+Alt+Shift+arrows resize, Alt+1..9 pick a window, Alt+Left and Alt+Right go to the previous or next window, Alt+Shift+Left and Alt+Shift+Right move it, and Alt+Up and Alt+Down switch session.
			- Alt+Left and Alt+Right stop reaching zsh and Neovim inside tmux, where they would otherwise move by word.
			- After the prefix, `x`, `k` and `K` kill a pane, window or session without asking. `h` and `v` split, `r` and `R` rename, `C` creates a session, `P` and `N` switch sessions, `q` reloads the config, and `?` shows Omarchy's key list instead of tmux's own.
			- Git on Omarchy gains `push.autoSetupRemote`, `diff.algorithm histogram`, `diff.mnemonicPrefix`, `commit.verbose`, `column.ui auto`, `branch.sort -committerdate`, `tag.sort -version:refname`, and `rerere.enabled` with `rerere.autoupdate`, which stages a conflict resolution Git has seen before. My `init.defaultBranch main` and `diff.colorMoved default` still win over Omarchy's `master` and `plain`.
			- No new Git alias appears, because my config already defines `co`, `br`, `ci` and `st` with the same meaning.
		- Layer Git only; tmux joins the exception list. Reply `git`.
			- Git gains the settings above. tmux stays byte for byte the Mac's file, and window 0 and Ctrl+Space are safe without restating anything.
			- tmux becomes a fifth exception, for taste rather than for a missing include directive, and Omarchy's tmux fixes stop reaching me.
		- Keep tmux and Git the same as on the Mac. Reply `keep`.
			- Both stay replaced, as today, and join the exception list. Only Ghostty is layered now.
			- No setting changes on any machine. Omarchy's later edits to both files are thrown away on the next apply, as they are today.
	- ## Evidence
		- Omarchy 4.6.1's shipped tmux config, `/usr/share/omarchy/config/tmux/tmux.conf`, identical to `~/.config/tmux/tmux.conf.omarchy` on this machine:
			- ```
			  set -g prefix C-Space
			  set -g prefix2 C-b
			  bind -N "Split pane vertically" -n M-Enter split-window -v -c "#{pane_current_path}"
			  bind -N "Split pane horizontally" -n M-S-Enter split-window -h -c "#{pane_current_path}"
			  bind -N "Kill pane" -n M-Escape kill-pane
			  bind -N "Kill pane" x kill-pane
			  bind -N "Kill window" k kill-window
			  bind -N "Kill session" K kill-session
			  bind -N "Switch to window 1" -n M-1 select-window -t 1
			  bind -N "Previous window" -n M-Left select-window -t -1
			  bind -N "Next window" -n M-Right select-window -t +1
			  bind -N "Previous session" -n M-Up switch-client -p
			  set -g base-index 1
			  setw -g pane-base-index 1
			  set -g status-position top
			  ```
		- Omarchy 4.6.1's shipped Git config, `/usr/share/omarchy/config/git/config`:
			- ```
			  [alias]
			  	co = checkout
			  	br = branch
			  	ci = commit
			  	st = status
			  [init]
			  	defaultBranch = master
			  [push]
			  	autoSetupRemote = true
			  [diff]
			  	algorithm = histogram
			  	colorMoved = plain
			  	mnemonicPrefix = true
			  [commit]
			  	verbose = true
			  [rerere]
			  	enabled = true
			  	autoupdate = true
			  ```
		- My tmux config, [`chezmoi/dot_config/tmux/tmux.conf`](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/tmux/tmux.conf), opens with "Config intention: keep close to the default tmux behavior." It sets no prefix, base index or status position, so Omarchy's would win there.
		- My Git config, [`chezmoi/dot_config/git/config`](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/git/config), defines `co = checkout`, `ci = commit`, `st = status`, `br = branch`, `defaultBranch = main` and `colorMoved = default`.
		- Window 0 is the manager's: the `tmux-ai-lazyvim` skill in [`chezmoi/dot_aiglobal/dot_rulesync/skills/tmux-ai-lazyvim/SKILL.md`](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_aiglobal/dot_rulesync/skills/tmux-ai-lazyvim/SKILL.md) says "window 0 of every session holds its general-purpose managing agent", and `mise run tmux:check-managers` "names each session whose window 0 is missing".
		- LazyVim, `lua/lazyvim/plugins/editor.lua`, lines 43–44 on this machine: `-- Simulate nvim-treesitter incremental selection` and `{ "<c-space>", mode = { "n", "o", "x" },`.
		- The design that asks this, with the inventory of every config Omarchy ships: `openspec/changes/layer-dotfiles-over-omarchy-configs/design.md` in [dotfiles PR 693](https://github.com/codekiln/dotfiles/pull/693).
		- Not yet seen on this machine: nobody has run tmux or Git here with Omarchy's file and the dotfiles' file layered.
	- ## My Decision
		- `layer`, answered in chat on [[2026-12-18 Fri]] and relayed by `encode-helper` at about 20:00; copied here at 20:37. Then: "it should layer on omarchy (not on other situations)": on macOS and WSL each config stays one plain, whole file.
	- ## Outcome
		- tmux and Git are layered on Omarchy, in [dotfiles PR 710, layer tmux and Git on Omarchy; plain files elsewhere](https://github.com/codekiln/dotfiles/pull/710). Omarchy's file comes first, and the dotfiles' settings load last.
		- tmux on Omarchy keeps Omarchy's status bar, theme and Alt keys. The dotfiles' file puts back `base-index 0`, `pane-base-index 0`, `prefix C-b` with no `prefix2`, and unbinds `C-Space`, so window 0 and LazyVim's Ctrl+Space keep working. A real tmux server started from the layered files reads exactly that.
		- Git on Omarchy reads Omarchy's `push.autoSetupRemote`, `rerere`, `commit.verbose` and sort settings, and the dotfiles' `init.defaultBranch main` and `diff.colorMoved default`.
		- Off Omarchy, nothing is layered. Each program's settings live once, in a shared template, which renders as the whole file on macOS and WSL and as `dotfiles.*` on Omarchy. That PR also took back the one-line Ghostty include file the earlier PR had given the Mac.
		- Closed [dotfiles issue 692, One way to layer my dotfiles over Omarchy's shipped configs](https://github.com/codekiln/dotfiles/issues/692), with the archive in [dotfiles PR 711](https://github.com/codekiln/dotfiles/pull/711).
		- Not yet on this machine: the next `tend-dotfiles` run applies it. It sets the current `~/.config/tmux/tmux.conf` and `~/.config/git/config` aside under `~/.local/state/agent-set-aside/` and starts both from Omarchy's copies.
		- Three kill bindings in Omarchy's `tmux.conf` were not disclosed above, and all act without asking: `bind -n M-Escape kill-pane` (root table, so Alt+Escape kills the current pane with no prefix, and a stray keypress could kill an agent's pane), `bind k kill-window` and `bind K kill-session`. Omarchy's `bind x kill-pane` also skips the confirmation tmux's own `x` has. The managing agent judged this reversible, so it did not come to codekiln. [dotfiles PR 715, Unbind Alt+Escape and confirm tmux kills on Omarchy](https://github.com/codekiln/dotfiles/pull/715), for [dotfiles issue 714, Omarchy tmux layer: confirm before kill-pane/window/session and unbind Alt+Escape](https://github.com/codekiln/dotfiles/issues/714), unbinds `M-Escape` and wraps `x`, `k` and `K` in `confirm-before`; the layering test checks it in a real tmux server. macOS and WSL are unchanged.
