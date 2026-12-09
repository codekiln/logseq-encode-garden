see-also:: [[Obsidian/CLI]], [[Marksman]], [[nvim/Plugin/render-markdown.nvim]]

- # Obsidian in nvim Cheat Sheet
	- Working in an [[Obsidian]] vault from [[LazyVim]]. Start nvim in the vault folder, so the paths below are vault paths, the same paths a `[[Folder/Page]]` link names.
	- Links come from the [[Marksman]] language server. It follows a link in the page body; it skips links in the frontmatter, such as `prev:`, `next:` and `entities:`. A link written inside backticks, such as `[[Obsidian/CLI]]`, is code, and Marksman doesn't follow it.
	- `<leader>` is `Space`.
	- ## Follow a link and come back
		- Each key works on the link in its row. Put the cursor on that link and press the key.
		- | Key | Action | Try it on |
		  |-----|--------|-----------|
		  | `gd` | Open the linked page | [[Obsidian/CLI]] |
		  | `gd` on a heading link | Open the page at that heading | a link such as `[[Folder/Page#Heading]]` in an Obsidian vault |
		  | `K` | Preview the linked page in a hover; the cursor stays here | [[Marksman]] |
		  | `Ctrl+o` | Back to the page you came from | |
		  | `Ctrl+i` | Forward again | |
		  | `gx` | Open a URL in the browser | <https://help.obsidian.md/> |
	- ## Open a link's page in the background, and keep this page
		- In a browser you open a link in a background tab and stay on the page you are reading. Neovim has no single key for that. The nearest built-in takes two keys and leaves the linked page as a buffer in the buffer line at the top. These keys work in the LazyVim config as it is, with nothing added.
		- `gd` then `<leader>bb` (`Space b b`) opens the linked page, then switches back to this page. The linked page stays in the buffer line. Try it on [[Obsidian/CLI]]
		- Do it again on another link to queue a second page, such as [[Marksman]]. A heading link's page opens at that heading when you go to it.
		- `Shift+l` and `Shift+h` move to the next and the previous buffer in the buffer line. `]b` and `[b` do the same.
		- `<leader>,` lists the open buffers in a picker. Enter opens one.
		- `<leader>bd` closes the buffer you are in and shows another one.
		- `<leader>bb` switches to the other buffer, the one you were in last. Neovim's own key for that is `Ctrl+^`, which WezTerm may not send.
	- ## Open a link's page in a split or a tab, and keep this page
		- `gd` opens the linked page in the window you are in. To keep this page in view, open the linked page in a new window or a new tab. Neovim has no single key for a background tab either. Try each key on [[Obsidian/CLI]]
		- `Ctrl+w ]` then `Ctrl+w T` then `gT` opens the linked page in a new tab and comes back to this page in the first tab. `gt` goes to the linked page's tab, and `gT` comes back. It follows the link because `tagfunc` is `v:lua.vim.lsp.tagfunc`, so the language server answers `Ctrl+w ]` as it answers `gd`.
		- `Ctrl+w ]` alone splits the window and opens the linked page in the new window. You see two windows: the linked page below, with the cursor in it, and this page above.
		- `Ctrl+w v` then `gd` splits side by side. You see two windows: this page on the left and the linked page on the right, with the cursor in it.
		- `:tab split` then `gd` opens the linked page in a new tab, with the cursor in it.
		- `Ctrl+w c` closes the window the cursor is in. In a tab with one window, it closes the tab.
	- ## See what links to this page
		- Put the cursor on the page's `# Title` heading and press `gr`. The picker lists every page that links here; Enter opens one.
		- `gr` on any other heading lists the links to that heading.
		- From a shell, read-only: `obsidian backlinks path="Folder/Page.md"`
	- ## Complete a link while typing
		- Type `[[` and the start of the folder path, such as `[[Meta/Entities/Jour`, then `Ctrl+x Ctrl+f` and `Ctrl+n` to pick the file. Delete the `.md` it adds.
		- After `[[Page Name#`, the completion menu lists that page's headings.
	- ## Create a page in its namespace folder
		- `:e Resources/Topic/Page\ Name.md` opens the new page. A backslash goes before each space.
		- Paste the frontmatter for its kind, as the matching page in `Meta/Entities/` describes:
		  ~~~yaml
		  ---
		  entities:
		    - "[[Meta/Entities/Person]]"
		  ---
		  ~~~
		- `:w ++p` saves it and creates any folder in the path that is missing.
		- File names are Title Case with spaces. A folder note is `Folder/Folder.md`, per [[Obsidian/Folder/Note]].
	- ## Rename or move a page so its links follow
		- The Obsidian app has to be running. Obsidian may open an "Update links" dialog asking whether to update the links to the page; answer it in the app.
		- Rename in place: `obsidian rename path="Folder/Old Name.md" name="New Name"`
		- Move to another folder: `obsidian move path="Folder/Page.md" to="Other Folder/"`
		- Run either from nvim as `:!obsidian ...`, then `:e` the page at its new path.
	- ## Find a page, search the vault, open today's journal
		- | Key or command | Action |
		  |-----|--------|
		  | `<leader><space>` | Find a page by file name |
		  | `<leader>/` | Search the text of every page |
		  | `<leader>sS` | Find a heading anywhere in the vault |
		  | `<leader>ss` | Find a heading on this page |
		  | `<leader>fr` | Recent pages |
		  | `:exe 'e Journals/'.strftime('%F').'.md'` | Today's journal |
		- `<leader><space>` and `<leader>/` search the whole repository, so when the vault is a subfolder of its repository, each path shows with the vault folder in front of it.
		- `obsidian daily:path` prints today's journal path, read-only.
		- To count how often a phrase occurs, select it and press `*`: the `[2/3]` count covers this page, and `:vimgrep //gj **/*.md` then `:echo len(getqflist())` covers the vault. [[nvim/Q/How-do-I-count-how-many-times-my-visual-selection-occurs]]
	- ## Open this page in the Obsidian app
		- `:!obsidian open path="%:."`
	- ## Preview the rendered page
		- | Key | Action |
		  |-----|--------|
		  | `<leader>um` | Toggle rendering in the buffer, with [[nvim/Plugin/render-markdown.nvim]] |
		  | `<leader>cp` | Preview in the browser, with markdown-preview.nvim |
		- Neither one renders a `[[wikilink]]` or an embed the way Obsidian does. The Obsidian app shows the page as it will look.
	- ## Gaps
		- Link completion inserts the wrong form. The Marksman completion menu turns `[[Meta/Ent` into `[[ai-agent]]`, a slug the vault doesn't use. A `.marksman.toml` in the vault folder with `[completion]` and `wiki.style = "file-path-stem"` may fix it, since Marksman would then complete vault paths.
		- Backlinks need the cursor on the `# Title` heading. A page with no title heading has no `gr` list; `obsidian backlinks` still works.
		- A new page gets no frontmatter on its own. A snippet or template per entity kind would fill it in.
		- Renaming and moving go through the Obsidian app and its dialog. Nothing in nvim updates the links.
		- Links in the frontmatter, such as a journal's `prev:` and `next:`, don't follow with `gd`. `gf` doesn't either, because the link has no `.md`.
		- Today's journal, opening the page in Obsidian, and creating a page have no key of their own.
