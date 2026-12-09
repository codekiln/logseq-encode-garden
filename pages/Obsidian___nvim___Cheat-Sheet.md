see-also:: [[Obsidian/CLI]], [[Marksman]], [[nvim/Plugin/render-markdown.nvim]]

- # Obsidian in nvim Cheat Sheet
	- Working in an [[Obsidian]] vault from [[LazyVim]]. Start nvim in the vault folder, so the paths below are vault paths, the same paths a `[[Folder/Page]]` link names.
	- Links come from the [[Marksman]] language server. It follows a `[[link]]` in the page body; it skips links in the frontmatter, such as `prev:`, `next:` and `entities:`.
	- `<leader>` is `Space`.
	- ## Follow a link and come back
		- | Key | Action |
		  |-----|--------|
		  | `gd` on a `[[Folder/Page]]` | Open the page |
		  | `gd` on a `[[Folder/Page#Heading]]` | Open the page at that heading |
		  | `K` on a link | Preview the linked page in a hover |
		  | `Ctrl+o` | Back to the page you came from |
		  | `Ctrl+i` | Forward again |
		  | `gx` on a URL | Open it in the browser |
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
