logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/Is-there-a-shortcut-to-show-or-copy-the-current-files-path-relative-to-the-git-root]]

- # Is there a quick way in [[lsg]] [[nvim]] yet to yank the Logseq namespace path to the current page?
	- Asked [[2026-12-27 Sun]].
	- ## [[AI Answer]]
		- **Short answer:** yes, since lsg v0.0.183 of [[2026-12-26 Sat]]. `\yp` (`<localleader>yp`, "yank page"), or `:Lsg name`, copies the page's full name, namespace included, such as `LazyVim/Q/How-do-I-see-the-message-log`. It is ready to paste inside a link's double brackets.
		- **What it does**
			- The key is `name = "<localleader>yp"` in the plugin's defaults ([logseq-gardener `lua/lsg/init.lua` lines 23–24](https://github.com/codekiln/logseq-gardener/blob/v0.0.183/lua/lsg/init.lua#L23-L24)) and runs `:Lsg name` ([`doc/lsg.txt` lines 115–117](https://github.com/codekiln/logseq-gardener/blob/v0.0.183/doc/lsg.txt#L115-L117)). It sits in the `\y` copy group beside `\yl` (link under the cursor), `\yr` (block reference) and `\ye` (block embed).
			- The command asks the `lsg lsp` server for the page's title, as `title::` or the file name gives it, and writes it to the unnamed register and the system clipboard ([`lua/lsg/commands.lua` lines 257–275](https://github.com/codekiln/logseq-gardener/blob/v0.0.183/lua/lsg/commands.lua#L257-L275)). So `p` in Neovim and paste in other apps both work.
			- The same name stays in view on the window's top line while the page scrolls; `<leader>uB` turns that line off and on.
			- All three arrived in [codekiln/logseq-gardener#1511](https://github.com/codekiln/logseq-gardener/pull/1511) "show a page's full name on the window's top line and walk its namespace with \h", which closed [codekiln/logseq-gardener#1374](https://github.com/codekiln/logseq-gardener/issues/1374) "Keep the current Logseq page name visible and navigate its namespace from LazyVim".
		- **Checked** on [[2026-12-27 Sun]] in a headless Neovim 0.13.0 running the deployed config with lsg's plugin and `lsg` both at v0.0.183, the clipboard replaced by a stand-in:
			- On `pages/LazyVim___Q___How-do-I-see-the-message-log.md`: `:verbose nmap <localleader>yp` reports a buffer-local `<Cmd>Lsg name<CR>` "Copy page name". `:Lsg name` and the keys `\yp` each put `LazyVim/Q/How-do-I-see-the-message-log` on the clipboard and in the unnamed register.
			- On `pages/LazyVim___Q___What is the default leader key%3F.md`: both copied `LazyVim/Q/What is the default leader key?`, the page's name as Logseq shows it, where the file name has `%3F`.
			- On `journals/2026_12_26.md`: nothing was copied, and lsg said "This buffer is not a page". A journal's link name, such as `2026-12-26 Sat`, has no copy key.
		- **When the key is missing** — a Neovim that started before lsg v0.0.183 arrived keeps the older plugin until it restarts. `:Lsg status` shows the server's version.
		- The copy of logseq-gardener under ghq was still at v0.0.182 on [[2026-12-27 Sun]], so its source has no `:Lsg name`; the links above point at the v0.0.183 tag.
		- For the file's path in place of the page's name, see [[LazyVim/Q/Why-doesnt-y-in-Neovim-show-a-p-entry-to-yank-the-current-files-path]] and [[LazyVim/Q/Is-there-a-shortcut-to-show-or-copy-the-current-files-path-relative-to-the-git-root]].
