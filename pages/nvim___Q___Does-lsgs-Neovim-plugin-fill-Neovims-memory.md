tags:: [[nvim]], [[Person/codekiln/GitHub/logseq-gardener]], [[Omarchy/Log/26/12/21-Mon]]
see-also:: [[nvim/Q/Why-did-Neovim-stay-alive-after-killing-the-tmux-session]]

- # Answer
	- No. lsg's Neovim plugin keeps almost no data in Lua or Neovim, and nothing it keeps grows without limit. One bug in the plugin can stop Neovim at the **Press ENTER** prompt by itself. The 2 GB Neovim heap from 2026-12-21 grew while Neovim sat at that prompt, but the steady stream of messages that filled it did not come from lsg's Lua.
	- Most of lsg's memory is in the Rust server: each `lsg lsp` holds about 440 MB of its own on logseq-encode-garden, and two Neovims on the same garden share none of it. [Issue #1419 · lsg lsp holds about 440 MB per Neovim on logseq-encode-garden](https://github.com/codekiln/logseq-gardener/issues/1419) tracks that.
- # What codekiln suspected
	- codekiln suspected that agents had moved data into Lua, and from Lua into Neovim, where nothing guards against running out of memory, when that data belonged in Rust.
	- The evidence was a 2 GB Neovim heap (the core is in logseq-garden's evidence folder for 2026-12-21). It held 5,244,849 records of 368 bytes, each with the text "Press ENTER or type command to continue". "lsg" appears 151 times in the heap, so lsg's data did not fill it.
- # What lsg's Lua keeps (plugin v0.0.156)
	- `lua/lsg/fold.lua`: `answered` (one number for each buffer), `asked` (one entry for each folding request not yet answered, removed when the answer arrives), `to_close` (one entry for each window, removed once its folds close) and `w:lsg_folded` (one key for each buffer a window has shown). Each is limited by the number of buffers and windows.
	- `lua/lsg/outline.lua`: two one-slot values that hold the last key for `.` to repeat, and one autocommand group for each buffer.
	- `lua/lsg/display.lua`: one saved highlight definition, plus the semantic-token extmarks that Neovim itself keeps for each buffer.
	- No timers, no retry loops and no message history. The plugin never restarts `lsg lsp`; Neovim starts it again only on a `FileType` event.
- # Measured in live Neovims
	- Twelve Neovims that answered a read-only probe on 2026-12-21, each in Normal mode and idle for two minutes or more: the Lua heap held 10–32 MB, as LazyVim's plugins usually need. No Neovim had an LSP client id above 4, so none had restarted a crashing server over and over. `:messages` held at most 8 lines.
	- Each of those Neovims used 36–63 MB of memory in total; the `lsg lsp` beside it on logseq-encode-garden used 438–455 MB.
- # The bug that stops Neovim at the prompt
	- One Neovim's `:messages` held this, from plugin v0.0.156:
		- ```
		  vim.schedule callback: ... Vim(foldclose):E490: No fold found
		  .../lsg-plugin/v0.0.156/lua/lsg/fold.lua:122: in function 'close_collapsed'
		  ```
	- When lsg closes the blocks a page marks `collapsed:: true`, it can ask Neovim to close a fold before the window's folds come from lsg. The error comes from a scheduled callback, so Neovim prints the whole traceback and stops at **Press ENTER**, with nobody at the keyboard. [Issue #1420 · Closing collapsed blocks raises E490 from a scheduled callback and holds Neovim at the hit-enter prompt](https://github.com/codekiln/logseq-gardener/issues/1420) has the fix.
- # How a held Neovim grows: the capped test
	- Each test ran Neovim 0.13 with lsg's plugin on a small practice garden, inside a private tmux server and a `systemd-run --user --scope -p MemoryMax=1G -p MemorySwapMax=0` scope. A scheduled error brought up the prompt, and the test left it there for 60 seconds while one kind of event kept arriving.
	- | Event while held at the prompt | Messages | Memory added |
	  |---|---|---|
	  | none | 0 | 0 |
	  | `vim.notify` every 10 ms | about 6,000 | 2.2 MB |
	  | a server that quits on start, started again by `FileType` every 100 ms | 3,969 | 0.8 MB |
	  | a real `lsg lsp` while a script rewrote a page 10 times a second | 0 | 0 |
	- Each message re-drew the prompt and added about 370 bytes that Neovim never gave back, which matches the core's 368-byte records. The 500-line message history does not account for it. The crash-loop test went on re-showing the prompt after Enter was pressed.
	- At 100 messages a second, 5.2 million records take about 15 hours to pile up.
- # What is still unknown
	- What sent about 100 messages a second to the held Neovim. lsg's Lua sends none on its own, and `lsg lsp` sends `window/showMessage` only when it cannot read the garden. A server that crashes over and over would do it only if something fired `FileType` again and again, such as repeated reloads of a page.
	- Whether the plugin should check for that case anyway: a Neovim with a crashing `lsg lsp` gets one warning for each restart.
