logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Tutorial/Use Claude Code from Neovim with sidekick.nvim]], [[My/AI/Rule/Dev/Workflow/tmux-AI-LazyVim]]

- # How can I send a reference from [[nvim]] to an agent other than the one [[nvim/Plugin/sidekick.nvim]] is attached to?
	- The setting: each [[tmux/Window]] runs an agent on the left and [[LazyVim]] on the right, and sidekick.nvim in that LazyVim is attached to that window's agent. Sending a line to an agent in another window or tmux session meant detaching with `<leader>ad`, attaching to the other agent with `<leader>as`, sending, then reversing both steps.
- ## [[AI Answer]]
	- **Short answer:** sidekick.nvim has no one-off send. Every send goes to an attached session, and sending to an unattached one attaches it for good. A short Lua function can bypass that: pick any running agent, render the reference, and paste it into that agent's pane, with nothing attached or detached. A prototype of it worked against test panes. Bind it to `<leader>ao` in Normal and Visual mode.
	- ### What sidekick.nvim does today
		- Source read at [sidekick.nvim e22f2d1](https://github.com/folke/sidekick.nvim/tree/e22f2d19e06440123ef03060952eae1b9a3e66d5), the copy LazyVim installed on 2026-12-19.
		- [`require("sidekick.cli").send()`](https://github.com/folke/sidekick.nvim/blob/e22f2d19e06440123ef03060952eae1b9a3e66d5/lua/sidekick/cli/init.lua#L171-L206) takes `name` or `filter`, and `filter.session` can name one session, such as `"tmux 1514842"` for the agent in the pane whose process id is 1514842. It hands the send to `State.with` with `attach = true`.
		- [`State.with`](https://github.com/folke/sidekick.nvim/blob/e22f2d19e06440123ef03060952eae1b9a3e66d5/lua/sidekick/cli/state.lua#L143-L176) sends only to attached sessions that match the filter. When none match, it opens the `Select CLI tool` picker and attaches what you pick. When more than one attached session matches, it opens the picker on every send.
		- [`Session.attach`](https://github.com/folke/sidekick.nvim/blob/e22f2d19e06440123ef03060952eae1b9a3e66d5/lua/sidekick/cli/session/init.lua#L170) adds the session to the attached set and leaves the others attached. Nothing detaches it afterwards.
		- Observed on 2026-12-19 with Neovim 0.13.0 and two test agents on a separate tmux server: after `send({ msg = "{this}", filter = { session = <other> } })`, both sessions were attached. From then on, `<leader>at` in that Neovim asks which agent to use every time.
		- The send itself is a paste: [`tmux load-buffer` then `tmux paste-buffer -t <pane>`](https://github.com/folke/sidekick.nvim/blob/e22f2d19e06440123ef03060952eae1b9a3e66d5/lua/sidekick/cli/session/tmux.lua#L168-L183). It works on any agent pane sidekick finds, attached or not, and it does not press Enter unless the caller asks for `submit`.
		- sidekick finds agents in every tmux session, because it lists panes with `tmux list-panes -a`. The picker tag in the dotfiles already shows each one's window and pane, and the conversation name Claude Code sets as the pane title ([dotfiles/chezmoi/dot_config/nvim/lua/plugins/sidekick.lua](https://github.com/codekiln/dotfiles/blob/e713c03a5988d440ba50070e22adc671f3f1b549/chezmoi/dot_config/nvim/lua/plugins/sidekick.lua)).
		- A reference names its file relative to Neovim's working directory ([`location.lua`](https://github.com/folke/sidekick.nvim/blob/e22f2d19e06440123ef03060952eae1b9a3e66d5/lua/sidekick/cli/context/location.lua#L26-L30)). An agent in another worktree or repository would look for `pages/Foo.md` in its own folder and find the wrong file or none.
	- ### The options
		- | Option | Keys per send | Harnesses | What it changes for you |
		  | --- | --- | --- | --- |
		  | Keep both agents attached | `<leader>at`, then pick: about 5 | every harness sidekick knows | no code; but every send in that Neovim asks which agent, including sends to its own |
		  | One-off send to a picked agent (recommended) | `<leader>ao`, a few letters of the window name, Enter: about 6 | every harness sidekick knows: Claude Code, Codex, Copilot CLI, cursor-agent | a new key; the window's own `<leader>at` stays a one-key send |
		  | Send through `mise run msg:send` | `<leader>ao`-style key, pick a registered name, type the instruction, Enter | Claude Code when it runs `msg:wait`, Codex; Copilot CLI and cursor-agent only if they read their inbox | the agent acts on it right away as a new turn |
		  | Paste with tmux into a picked pane | same as the one-off send | any pane | rebuilds what the one-off send gets from sidekick: the reference format and the agent list |
		- **Keep both attached.** Attach the second agent with `<leader>as` and leave the first attached. The tutorial describes this: with two agents connected, a picker asks which one gets the text. It costs a picker on every send, so it suits a short stretch of work with two agents more than a standing setup.
		- **One-off send.** Pick from the same list `<leader>as` shows, minus the agents already attached. The function renders `{this}` in Normal mode or `{selection}` in Visual mode, the same way `<leader>at` and `<leader>av` do, and pastes it into the picked pane. The path is written relative to the target agent's folder when the file is inside it, and absolute otherwise. It does not press Enter, so you switch to that window to add what you want the agent to do with it, as you do after `<leader>at` today.
		- **Through `msg:send`.** `msg:send` ([dotfiles/chezmoi/dot_config/mise/tasks/msg/executable_send](https://github.com/codekiln/dotfiles/blob/e713c03a5988d440ba50070e22adc671f3f1b549/chezmoi/dot_config/mise/tasks/msg/executable_send)) leaves a file in the agent's inbox and, for Codex, queues it with `codex queue`. Neither touches the agent's composer. But the agent starts working as soon as the message arrives, so the instruction has to travel with the reference, typed in a Neovim prompt. Neovim is not a registered session, so the call needs `--from codekiln`, and the reply line it adds would point at a name nobody reads. An agent that receives it reads `@path#L22` as plain text and opens the file itself.
		- **tmux paste.** Listing panes with `tmux list-panes -a` and pasting with `tmux paste-buffer` is what sidekick already does inside the one-off send. Doing it by hand loses sidekick's agent detection and each harness's reference format, such as Claude's `#L22-30`.
	- ### A message you were typing in the target pane
		- Every option that pastes, including sidekick's own `<leader>at`, puts the text into the agent's composer at its cursor. If you left a half-written message there, the reference lands inside it. Nothing is sent, because none of these options press Enter; you see the combined text when you switch to that window.
		- `msg:send` never touches the composer. Its risk runs the other way: the agent acts on the message at once, before you look.
		- An agent that types into another pane with tmux `send-keys` can't see a half-written message there. With these options you start the send and choose the pane yourself.
	- ### Recommendation
		- Add the one-off send to the dotfiles, bound to `<leader>ao` ("send to other agent") in Normal and Visual mode. No LazyVim AI extra uses `<leader>ao`.
		- It needs one change, in `chezmoi/dot_config/nvim/lua/plugins/sidekick.lua`: the function below and a `keys` entry beside `<leader>az` that calls it.
		- Prototype run on 2026-12-19: two test agents on a separate tmux server, one attached the way `tmux:ai-lazyvim` attaches. The function sent `@/…/repoA/note.md#L2 :C2` to the unattached agent, whose folder was another directory, so the path came out absolute. The attached set was the same before and after.
		- ~~~lua
		  -- Send {this}, or {selection} in Visual mode, to a running agent that is not attached,
		  -- without attaching it. State.with attaches whatever it sends to, so this goes around it.
		  local function send_to_other_agent()
		    local Util = require("sidekick.util")
		    local State = require("sidekick.cli.state")
		    local Select = require("sidekick.cli.ui.select")
		    local msg = Util.visual_mode() and "{selection}" or "{this}"
		    local ctx = require("sidekick.cli.context").get() -- before the picker takes focus
		    local targets = vim.tbl_filter(function(s)
		      return s.session and not s.attached
		    end, State.get({ started = true }))
		    if #targets == 0 then
		      return Util.warn("No other running agent")
		    end
		    Util.exit_visual_mode()
		    vim.ui.select(targets, {
		      prompt = "Send reference to:",
		      kind = "sidekick_cli",
		      format_item = function(s)
		        return table.concat(vim.tbl_map(function(p) return p[1] end, Select.format(s)))
		      end,
		      snacks = { format = Select.format },
		    }, function(state)
		      if not state then return end
		      -- Relative inside the target's folder, absolute outside it.
		      ctx.ctx.cwd = state.session.cwd or ctx.ctx.cwd
		      local _, text = ctx:render({ msg = msg })
		      if not text then return Util.warn("Nothing to send.") end
		      state.session:send(state.tool:format(text) .. "\n")
		      Util.info(("Sent to `%s` in %s"):format(state.tool.name, state.session.mux_session or "?"))
		    end)
		  end
		  ~~~
		- The function reaches into `sidekick.cli.state`, `sidekick.cli.context` and `sidekick.cli.ui.select`, which sidekick.nvim does not document as public. A sidekick.nvim update could break it; the failure would show as an error on `<leader>ao`, and `<leader>at` would keep working.
