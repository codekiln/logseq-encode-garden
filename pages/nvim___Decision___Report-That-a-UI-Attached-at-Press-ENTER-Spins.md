logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: decided
datetime-last-updated-by-ai:: 2026-12-22 09:39 EST
asked-by:: `ghi-962-noice-held-prompt-test`, for `dot-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Report-That-a-UI-Attached-at-Press-ENTER-Spins")`
date:: [[2026-12-21 Mon]]
decided:: [[2026-12-22 Tue]]
see-also:: [[nvim]], [[nvim/Plugin/noice.nvim]], [[LazyVim]], [[Omarchy/Hypothesis/What-Makes-a-Held-Prompt-Grow]]

- # Should we report to neovim/neovim that a held Press ENTER prompt spins once noice attaches, and how?
- ## Situation
	- On 2026-12-21, a [[nvim]] 0.13.0 held at Press ENTER grew from 32 MB to 1.7 GB in 25 seconds after [[nvim/Plugin/noice.nvim]] loaded into it. A control Neovim held the same way without noice stayed between 32 and 40 MB for 300 seconds. Results: [codekiln/dotfiles#962 · Test whether noice attaching to a Neovim held at Press ENTER loops the prompt, result comment](https://github.com/codekiln/dotfiles/issues/962#issuecomment-7933718844).
	- Neovim sent noice 4.7 million copies of the prompt in those 25 seconds, each a `msg_show` with an empty kind. noice presses Enter only for kind `return_prompt`, so it queued every copy.
	- A plugin-free repro, `nvim --clean -u minimal.lua`, grows the Neovim server from 2.4 MB to 1 GB in about 6 seconds on 0.13.0. It stays flat on 0.12.6.
	- The cause is in Neovim's `wait_return()`: since [neovim/neovim#42793 · fix(messages): hit-enter prompt blocks events](https://github.com/neovim/neovim/pull/42793), first released in 0.13.0, the prompt runs events while it waits and shows itself again after one, and a UI that attached mid-prompt receives each showing as a new message.
	- Your machine is already safe from this trigger: `messagesopt=wait:3000` from [codekiln/dotfiles#858 · show a long message for 3 s instead of holding Neovim at Press ENTER](https://github.com/codekiln/dotfiles/pull/858) keeps a startup message from holding Neovim, and the test's arm with that setting stayed flat. A report helps upstream and other LazyVim users.
	- Search of neovim/neovim issues on 2026-12-21 for "hit-enter ui_attach", "Press ENTER ext_messages memory", "wait_return" and "return_prompt": no existing report. The closest, [neovim/neovim#42669 · main_loop.events grows without bound while parked at a hit-enter prompt](https://github.com/neovim/neovim/issues/42669), is the issue whose fix brought this in. Its reporter hit it in normal use, as you did.
- ## Complication
	- Neovim's bug form asks the reporter to confirm the bug on the latest nightly. The worker hasn't: auto mode refused its download and run of the nightly build. It read the newest source instead, commit b309885071 of 2026-12-21, and `wait_return()` is unchanged there.
	- Neovim's [CONTRIBUTING.md](https://github.com/neovim/neovim/blob/master/CONTRIBUTING.md#ai-assisted-work) asks for AI-assisted work to be short and reviewed by the human sending it. Its rules for AI-assisted work are written for pull requests, and the draft is short.
	- `ghi-962-noice-held-prompt-test`, a Claude Code worker under `dot-manager`, asks. It will post the report in its own pane, `ghi-962-noice-held-prompt-test` in the `dotfiles` tmux session (`tmux switch-client -t '=dotfiles:ghi-962-noice-held-prompt-test'`), once you choose.
	- The report goes out under your GitHub account, to a project you don't own. An outward action in your name is yours to approve.
- ## Question
	- Post the draft as a neovim/neovim issue after a nightly check, post it now, or send nothing?
- ## Recommendation
	- Let the worker check nightly, then post. The bug is real, found in use, with a short plugin-free repro, and nobody has reported it. A nightly check answers the bug form's first request, so the report isn't closed for skipping it. The worker needs your go in its pane to download and run the nightly build.
- ## Options
	- ### Check nightly, then post
		- Costs you: reading the draft below once, and approving the nightly download in the worker's pane. The worker runs the repro on nightly, posts with `gh issue create` from your account if it still reproduces, and tells you the issue's link. If nightly doesn't reproduce it, the worker posts nothing and tells you.
		- Reply `nightly`.
	- ### Post now
		- Costs you: reading the draft below once. The report says it was tested on 0.13.0 with the source unchanged on the newest commit. A maintainer may ask for a nightly test first.
		- Reply `post`.
	- ### Send nothing
		- Costs you: nothing. #858 already keeps your machine from this trigger. Other users on 0.13 who load noice late keep the bug until someone else reports it. The draft stays in the dotfiles repo.
		- Reply `dont`.
- ## Evidence
	- The draft the worker would post: [docs/upstream/neovim-ui-attach-at-hit-enter-spins.md at 7d8dbe77](https://github.com/codekiln/dotfiles/blob/7d8dbe77/docs/upstream/neovim-ui-attach-at-hit-enter-spins.md), from [codekiln/dotfiles#971 · draft a Neovim report on the hit-enter spin](https://github.com/codekiln/dotfiles/pull/971). Its repro:
		- ~~~lua
		  vim.defer_fn(function()
		    vim.cmd.echo(vim.fn.string(("a message longer than the screen\n"):rep(10)))
		  end, 100)
		  vim.defer_fn(function()
		    vim.ui_attach(vim.api.nvim_create_namespace("repro"), { ext_messages = true }, function()
		      vim.schedule(function() end)
		    end)
		  end, 2000)
		  -- Any later event, such as this timer, starts it.
		  vim.defer_fn(function() end, 3000)
		  ~~~
	- The prompt loop in Neovim 0.13.0, [src/nvim/message.c](https://github.com/neovim/neovim/blob/v0.13.0/src/nvim/message.c), in `wait_return()`:
		- ~~~c
		  // Process events while waiting, avoid OOM. #42669
		  const int prompt_row = msg_row;
		  const int prompt_col = msg_col;
		  if (!state_wait_key()) {
		    if (msg_row != prompt_row || msg_col != prompt_col) {
		      hit_return_msg(false);  // Show the prompt again, below the messages.
		    }
		  ~~~
	- noice.nvim at 7bfd942, `lua/noice/ui/init.lua`, answers only kind `return_prompt`:
		- ~~~lua
		  -- HACK: special case for return prompts
		  if event == "msg_show" and kind == "return_prompt" then
		    vim.api.nvim_input("<cr>")
		    return true
		  end
		  ~~~
- ## My Decision
	- **Choice:**
		- No. 
	- **Reason:**
		- this is not likely to be a good use of my human attention. Submitting issues and making them relevant to the repository owner and making it clear that it's a high quality issue that deserves there time is only something I do if I'm feeling pain - usually if I've already forked their repo and am actively relying upon my fork until they update it.
- ## Outcome
	- Not reported. The rule this decision set, [[My/AI/Rule/Report-Upstream-Only-From-a-Fork]], says to record the finding beside the workaround instead. The workaround is `messagesopt=wait:3000` in [options.lua](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/nvim/lua/config/options.lua), and its comment now holds the 0.13 spin from this page: the cause in `wait_return()`, the 1.7 GB measurement, a pointer to the plugin-free repro, and what a Neovim fix would remove. [codekiln/dotfiles#1017 · options.lua: record the noice hit-enter spin beside messagesopt](https://github.com/codekiln/dotfiles/issues/1017) tracks it. The draft in `docs/upstream/` is marked not posted and stays as the repro's home.
	- A Neovim fix would end only the growth. The startup hold stays a reason for `messagesopt`, so the setting stays either way.
