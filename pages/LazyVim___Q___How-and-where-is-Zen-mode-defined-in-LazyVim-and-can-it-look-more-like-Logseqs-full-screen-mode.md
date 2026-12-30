logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[LazyVim/Q/Does-LazyVim-have-a-focus-mode-for-writing-centered-at-a-readable-width]], [[nvim/Plugin/snacks.nvim/Zen/Q/How-might-we-customize-snacks.nvim-Zen-with-logseq-gardener-so-Zen-mode-integrates-more-carefully-with-lsg]]

- # How and where is Zen mode defined in [[LazyVim]]? It's not good enough for me, especially in [[Logseq]] pages. I'd prefer the sides of the page to be black, just one buffer, and a blank line between each line visually, so there's some space. It should be more like Logseq's zen mode or full screen mode.
	- ## [[AI Answer]]
		- **Short answer:** LazyVim only maps the keys. Zen itself is [[nvim/Plugin/snacks.nvim/Zen]], a centered float over a dimmed copy of the screen. Black sides and one buffer are one setting away: make the dimmed layer opaque black, and the other windows, the buffer tabs and the statusline disappear behind it. A blank line between lines is the hard one. Neovim draws on a fixed grid of terminal cells, so the only way to space every line of wrapped prose is to raise [[Ghostty]]'s cell height, which spaces the whole terminal. Neovim itself can only add an empty line between Logseq blocks.
		- ## Where Zen is defined
			- **The keys, in LazyVim.** `lua/lazyvim/config/keymaps.lua` in LazyVim v16.1.0, [lines 205–206](https://github.com/LazyVim/LazyVim/blob/v16.1.0/lua/lazyvim/config/keymaps.lua#L205-L206), the copy installed on my machine:
				- ~~~lua
				  Snacks.toggle.zoom():map("<leader>wm"):map("<leader>uZ")
				  Snacks.toggle.zen():map("<leader>uz")
				  ~~~
				- `<leader>uz` ([[Key/Space]] [[Key/U]] [[Key/Z]]) toggles Zen. `<leader>uZ` ([[Key/Space]] [[Key/U]] [[⇧]] + [[Key/Z]]) and `<leader>wm` ([[Key/Space]] [[Key/W]] [[Key/M]]) toggle [[nvim/Plugin/snacks.nvim/Zen/Zoom]], which fills the screen with the current split instead of centering it.
			- **The behavior, in snacks.nvim.** `lua/snacks/zen.lua` at commit [f0b53692](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/zen.lua), the copy LazyVim installed on 2026-12-24. The defaults are on [lines 14–67](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/zen.lua#L14-L67):
				- | Option | Default | What it does |
				  | --- | --- | --- |
				  | `win.width` | `120` | Width of the centered float, in columns. My dotfiles set `100`. |
				  | `win.height` | 0 | The full height of the screen, less the command line. |
				  | `win.backdrop` | `{ transparent = true, blend = 40 }` | An empty float under Zen that covers the whole screen in black at 40% transparency. |
				  | `win.wo.winhighlight` | `"NormalFloat:Normal"` | Paints the float in the colorscheme's normal background, not the float color. |
				  | `show.statusline`, `show.tabline` | `false` | The float starts at the top row and ends above the command line, so it covers the buffer tabs and the statusline. |
				  | `toggles.dim` | `true` | Dims the lines outside the current scope, the same switch as `<leader>uD` ([[Key/Space]] [[Key/U]] [[⇧]] + [[Key/D]]). |
				  | `toggles.git_signs`, `toggles.mini_diff_signs` | `false` | Hides the change marks in the sign column. |
				  | `toggles.diagnostics`, `toggles.inlay_hints` | commented out | Left on. Add either to hide it. |
				  | `center` | `true` | Runs `zz` ([[Key/Z]] [[Key/Z]]) on open, so the cursor line sits mid-screen. |
				- Zen saves each toggle's state when it opens and puts it back when it closes ([lines 176–204](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/zen.lua#L176-L204)). It closes by itself when the cursor goes to a window that isn't a float.
			- **My overrides.** `chezmoi/dot_config/nvim/lua/plugins/snacks-zen.lua` in [codekiln/dotfiles](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/nvim/lua/plugins/snacks-zen.lua) sets the width to 100 and turns off the number, sign and status columns in the float. It leaves the backdrop and the toggles at their defaults.
		- ## What the sides are now
			- The sides are a second float that snacks.nvim draws under Zen: an empty buffer the size of the screen, colored `#000000` ([win.lua lines 1041–1097](https://github.com/folke/snacks.nvim/blob/f0b53692ffae53647b2cfd2627e8d9254994fa04/lua/snacks/win.lua#L1041-L1097)). Zen's `blend = 40` makes that black layer 40% see-through, so the buffer tabs, the statusline, the file explorer and any other split still show through it, dimmed. That is why Zen doesn't feel like one buffer.
			- Outside Neovim there are two more edges: Ghostty's 14-pixel window padding, in the terminal's background color, and [[tmux]]'s status line and any other pane in the window.
			- Checked in headless Neovim with my config on a 300-column screen: the default backdrop was 300 columns wide with `winblend=40` over `#000000`, behind a 100-column float at column 100.
		- ## Black sides
			- Set the backdrop's blend to 0. The black layer becomes opaque:
				- ~~~lua
				  zen = { win = { backdrop = { blend = 0 } } }
				  ~~~
			- Checked in the same headless run: with `blend = 0` the backdrop had `winblend=0` and the `SnacksBackdrop_000000` color, `#000000`.
			- The page stays my colorscheme's background, [[Catppuccin]]'s `#1e1e2e`, so the column reads as a dark page on black, the way Logseq's content column sits on its background. To make the page black too, set the float's `winhighlight` to a group with a black background.
			- Two limits. With a transparent colorscheme, snacks.nvim draws no color at all and the terminal's own background shows. With `blend = 100` snacks.nvim skips the backdrop entirely.
			- For the rest of the screen: zoom the tmux pane with [[tmux/Prefix]] [[Key/Z]] ([[tmux/Pane/Zoom]]), and full-screen Ghostty with [[⌘]] + [[Key/F]] ([[Omarchy/Keyshort/Window/Full-Screen]]). Ghostty's padding takes its background color, so setting Ghostty's background to black makes that edge black as well.
		- ## Just one buffer
			- Once the backdrop is opaque, nothing but the Zen float shows in Neovim: the float already covers [[nvim/Plugin/bufferline.nvim]]'s tabs and the statusline, and the black layer hides every other split. Only the command line stays at the bottom. Setting `cmdheight = 0` in `on_open`, and back in `on_close`, would hide it too; [[nvim/Plugin/noice.nvim]] then shows commands in a popup.
			- `on_open` and `on_close` can also zoom the tmux pane when Zen opens and unzoom it when Zen closes, so `<leader>uz` alone takes the whole terminal.
		- ## A blank line between lines
			- **Neovim can't change the line height.** It draws on the terminal's grid of cells. [[nvim/Option/linespace]] adds pixels between lines only in a graphical front end such as [[Neovide]]; `:h 'linespace'` says "only in the GUI".
			- **Virtual lines space blocks, not lines.** An extmark with `virt_lines` draws an empty line under or over a buffer line, which the cursor skips and the file never holds ([:h nvim_buf_set_extmark()](https://neovim.io/doc/user/api.html#nvim_buf_set_extmark())). A Logseq block is one long buffer line that `wrap` folds onto several screen rows, and a virtual line can only go between buffer lines, never between the screen rows of one wrapped line. So virtual lines put space between Logseq blocks, which [[lsg/Q/Is-there-a-way-to-add-more-space-between-Logseq-blocks-in-LazyVim]] already sketches, and none inside a long Logseq block. They also halve how much of a page fits on the screen, and a gap above the very first line of a buffer stays hidden until the window scrolls.
			- **The terminal can space every line.** Ghostty's `adjust-cell-height` makes each cell taller and centers the text in it; `adjust-cell-height = 50%` spaces lines about the way Logseq's `line-height: 1.5` does. It applies to every program in that terminal, not to Zen alone. A Ghostty started with configuration flags runs as its own instance (`gtk-single-instance = detect`, per `ghostty +show-config --default --docs` in Ghostty 1.4.0), so a separate writing window can carry the taller cells while my everyday terminal keeps its density:
				- ~~~sh
				  ghostty --adjust-cell-height=50% --background=000000 -e nvim <page>
				  ~~~
			- Nothing in snacks.nvim, render-markdown.nvim or lsg spaces lines today. snacks.nvim's Zen has no spacing option, and render-markdown.nvim adds whole lines only around headings.
		- ## What Logseq's own modes look like
			- Logseq has no mode named Zen. Its writing view is a combination of toggles, from `src/main/frontend/modules/shortcut/config.cljs` in [logseq/logseq](https://github.com/logseq/logseq/blob/master/src/main/frontend/modules/shortcut/config.cljs):
				- `t w`, "Toggle wide mode", widens the content column from `--ls-main-content-max-width` to `--ls-main-content-max-width-wide` ([container.css](https://github.com/logseq/logseq/blob/master/src/main/frontend/components/container.css)).
				- `t d`, "Toggle document mode", hides the bullets and the guide lines between nested Logseq blocks ([block.css](https://github.com/logseq/logseq/blob/master/src/main/frontend/components/block.css), `.content.doc-mode`).
				- `t l` and `t r` hide the left and right sidebars.
				- The desktop app's full screen only shifts the header's buttons; it hides nothing else.
			- Logseq spaces lines with `line-height: 1.5` on the body ([common.css](https://github.com/logseq/logseq/blob/master/src/main/frontend/common.css)), half a line of space under each line rather than a full blank line, and every Logseq block has a little padding above and below.
			- So the target is a single column of readable width, centered on a plain background, with no sidebars, and both lines and Logseq blocks spaced apart. The first two are a Zen setting away. Spacing between Logseq blocks takes lsg, and spacing between the lines of one Logseq block takes the terminal.
		- ## Does lsg have a writing view?
			- No. [[lsg]]'s Neovim plugin has no Zen or writing view, and no open issue asks for one. It does register its display settings as Snacks toggles, such as `lsg_codelens` and `lsg_strikethrough` (`lua/lsg/toggle.lua`, from [logseq-gardener#1363 Register lsg's display settings as Snacks toggles](https://github.com/codekiln/logseq-gardener/issues/1363)), so a Zen config can already switch lsg's display while writing. None of the toggles spaces blocks.
		- ## Recommended design
			- **In my dotfiles,** `chezmoi/dot_config/nvim/lua/plugins/snacks-zen.lua`:
				- `win.backdrop = { blend = 0 }`, for black sides and one visible buffer.
				- Keep `width = 100`, close to the reading width of lsg's static site, as the [[nvim/Plugin/snacks.nvim/Zen/Q/How-might-we-customize-snacks.nvim-Zen-with-logseq-gardener-so-Zen-mode-integrates-more-carefully-with-lsg]] page estimates.
				- `on_open` zooms the tmux pane when it isn't zoomed and sets `cmdheight = 0`; `on_close` puts both back.
				- `toggles = { dim = false, git_signs = false, lsg_block_gaps = true }` once lsg has that toggle. Dimming fights the evenly lit page Logseq shows.
				- Optionally, a writing-window command in the dotfiles, such as a [[mise]] task, that starts the Ghostty above with taller cells and a black background on one page.
			- **In lsg,** a new `lsg_block_gaps` display setting and Snacks toggle that draws an empty virtual line above each Logseq block, beside `lsg_embeds` in `lua/lsg/toggle.lua`. It belongs in lsg because lsg knows where a Logseq block starts, so it can skip fenced code and block properties, and it already draws virtual lines for embeds in `lua/lsg/embed.lua`.
			- Until both land, the nearest I can get by hand: [[⌘]] + [[Key/F]], [[tmux/Prefix]] [[Key/Z]], then `:lua Snacks.zen({ win = { backdrop = { blend = 0 } } })`.
