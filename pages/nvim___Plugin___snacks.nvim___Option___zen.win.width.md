logseq-entity:: [[Logseq/Entity/Software/Option]]

- # `zen.win.width`
	- The width of [[nvim/Plugin/snacks.nvim/Zen]]'s centered window, in columns. It belongs to the `zen` window style of [[nvim/Plugin/snacks.nvim]], defined in `lua/snacks/zen.lua`.
	- ## Values
		- A number of columns. Default `120`.
		- `0` means the full width of the screen, which is what [[nvim/Plugin/snacks.nvim/Zen/Zoom]] uses through its own `zen.zoom.win.width = 0`. Setting `zen.win.width` doesn't change zoom's width.
		- snacks.win also accepts a number below 1 as a fraction of the screen, such as `0.6` for 60%.
	- ## Setting it
		- In a snacks.nvim plugin spec:
			- ~~~lua
			  {
			    "folke/snacks.nvim",
			    opts = { zen = { win = { width = 100 } } },
			  }
			  ~~~
		- For one call, without changing the config: `:lua Snacks.zen({ win = { width = 80 } })`.
		- To inspect the configured value: `:lua print(Snacks.config.zen.win.width)`.
	- ## In codekiln's config
		- `100`, in `chezmoi/dot_config/nvim/lua/plugins/snacks-zen.lua` from [codekiln/dotfiles#835](https://github.com/codekiln/dotfiles/pull/835): narrow enough for a wrapped prose line to read easily, wide enough for a few levels of Logseq indentation.
