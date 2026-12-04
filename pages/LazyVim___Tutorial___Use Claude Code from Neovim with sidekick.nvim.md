tags:: [[Diataxis/Tutorial]]
logseq-entity:: [[Logseq/Entity/Diataxis/Tutorial]]
see-also:: [[nvim/Plugin/sidekick.nvim]], [[LazyVim/Q/Which Neovim plugin for Claude Code or Codex should I install first?]], [[LazyVim/Q/Which Neovim plugins let me use Claude Code or Codex the way the VS Code extensions do?]]

- # Tutorial: Use [[Claude/Code]] from [[LazyVim]] with [[nvim/Plugin/sidekick.nvim]]
	- ## What You'll Create
		- We will open this page in [[nvim]], start Claude Code in its own [[tmux]] window, send it a line, a selection and the whole page, ask it about them, restart Neovim and reconnect to the same conversation, then run [[Codex]] beside it.
	- ## Prerequisites
		- The `ai.sidekick` LazyVim extra and the `lua/plugins/sidekick.lua` settings from [[Person/codekiln/GitHub/dotfiles]], deployed to `~/.config/nvim`. Those settings run each CLI in a new window of the current tmux session.
		- Neovim running inside tmux. Outside tmux, sidekick.nvim opens the CLI in a Neovim terminal instead, and the steps about tmux windows do not apply.
		- `claude` and `codex` installed and signed in.
		- Leader is `<Space>`. The tmux prefix is `Ctrl-b`, tmux's default. `Ctrl-b l` means press `Ctrl-b`, let go, then press `l`.
	- ## Learning Goals
		- Start Claude Code from Neovim and move between the two tmux windows.
		- Send Claude the cursor's location, a selection or the whole file.
		- Reconnect to a running Claude after restarting Neovim.
		- Run Codex as a second CLI and choose which one gets each send.
	- ## Steps
		- ### 1. Open this page in Neovim inside tmux
			- In a tmux window, run:
			  ~~~sh
			  cd "$(ghq list --full-path --exact github.com/codekiln/logseq-encode-garden)"
			  nvim "pages/LazyVim___Tutorial___Use Claude Code from Neovim with sidekick.nvim.md"
			  ~~~
			- Neovim opens this page. The CLIs you start below run in the garden's root, the directory Neovim started in.
		- ### 2. Start Claude with `<leader>as`
			- In Normal mode, press `<leader>as`. A picker titled `Select CLI tool` opens.
			- Rows marked with `[tmux:<session>]` are CLIs that are already running, including ones in other tmux sessions. A row with a bare name, such as `claude`, starts a new one.
			- Move to the bare `claude` row and press `<CR>`.
			- A new tmux window named `claude` appears in the status bar, and Claude Code starts in it. The cursor stays in Neovim.
			- Press `Ctrl-b l` to go to the Claude window, and `Ctrl-b l` again to come back to Neovim. `Ctrl-b l` is tmux's key for the window you were in last.
			- Notice: if Claude asks whether you trust the folder, answer it in the Claude window. Claude asks once per folder.
		- ### 3. Send the cursor's location with `<leader>at`
			- Type `/Send the cursor` and press `<CR>`. The cursor lands on this step's heading.
			- Press `<leader>at`.
			- Press `Ctrl-b l`. Claude's prompt holds `@"pages/LazyVim___Tutorial___Use Claude Code from Neovim with sidekick.nvim.md"#L33 :C13`, a reference to the file, line and column of the cursor. The quotes are there because the file name has spaces.
			- Type `What does this step teach? Answer in one sentence.` after it and press `<CR>`. Claude reads the page and answers about this step.
			- Press `Ctrl-b l` to return to Neovim.
			- Notice: `<leader>at` works on a selection too, and then it sends the range of lines. Claude reads the lines itself; the prompt holds only the reference.
		- ### 4. Send a selection with `<leader>av`
			- Type `/Send a selection` and press `<CR>`. Press `V`, then `4j` to select the heading and the next four lines, and press `<leader>av`.
			- Press `Ctrl-b l`. The prompt now holds those five lines themselves, starting with this step's heading.
			- Press `<Esc>` twice in the Claude window to clear the prompt, then `Ctrl-b l` to go back.
			- Notice: `<leader>av` pastes the text, so it suits code that is not saved yet. `<leader>at` sends a reference to the saved file.
		- ### 5. Send the whole page with `<leader>af`
			- In Normal mode, press `<leader>af`.
			- Press `Ctrl-b l`. Claude's prompt holds `@"pages/LazyVim___Tutorial___Use Claude Code from Neovim with sidekick.nvim.md"`, a reference to the whole file.
			- Clear it with `<Esc>` twice, and press `Ctrl-b l` to return.
		- ### 6. Restart Neovim and reattach with `<leader>aa`
			- Quit Neovim with `:qa`. The `claude` window stays in the status bar, and Claude is still running in it.
			- Run the `nvim` command from step 1 again, then press `<leader>aa`.
			- The `Select CLI tool` picker lists the running Claude, marked `[tmux:<this session>]`. Pick that row.
			- Type `/Restart Neovim` and press `<CR>`, then press `<leader>at`. Press `Ctrl-b l`: the location arrives in the same Claude window, below the answer from step 3.
			- Notice: in a fresh Neovim, `<leader>at` with no Claude attached starts a new one. Attach with `<leader>aa` first to keep the conversation.
		- ### 7. Run Codex beside Claude
			- Back in Neovim, press `<leader>as`, type `codex` to filter the list, and press `<CR>`. A second tmux window named `codex` opens with Codex in it.
			- Type `/Run Codex` and press `<CR>`, then press `<leader>at`. With two CLIs attached, a picker asks which one gets the text. Pick `codex`.
			- Press `Ctrl-b w`. tmux lists the session's windows. Move to `codex` and press `<CR>`. Codex's prompt holds the same reference, written `@pages/… :L55:C13`, exactly as sidekick.nvim sent it.
			- Ask it `What does this step teach? Answer in one sentence.` and press `<CR>`.
			- Press `Ctrl-b l` to return to Neovim. Press `<leader>ad` and pick `codex`. Neovim detaches from Codex, and Codex keeps running in its window.
			- Press `<leader>at` again. With only Claude attached, the location goes straight to Claude with no picker.
			- Notice: `Ctrl-b l` goes back to the window you were in last, so it reaches Codex only after you have visited Codex once. `Ctrl-b w` reaches any window by name.
		- ### 8. Close the CLIs
			- In each CLI's window, quit it the usual way: `/exit` in Claude, `Ctrl-c` twice in Codex. The window closes with the CLI.
	- ## What You've Learned
		- `<leader>as` starts a CLI in a new tmux window, and `Ctrl-b l` moves between it and Neovim.
		- `<leader>at` sends a reference to the cursor's line or the selected range, `<leader>av` sends the selected text, and `<leader>af` sends a reference to the whole file.
		- A CLI outlives Neovim, and `<leader>aa` attaches a new Neovim to it.
		- With several CLIs attached, each send asks which one gets it, and `<leader>ad` detaches one without stopping it.
	- ## Next Steps
		- [[nvim/Plugin/sidekick.nvim]] lists the other CLIs it runs, including `copilot` and `cursor-agent`, and covers Copilot's next edit suggestions on `<tab>`.
		- `<leader>ap` opens a list of ready-made prompts, such as explaining or reviewing the code under the cursor.
