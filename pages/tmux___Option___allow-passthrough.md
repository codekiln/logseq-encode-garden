logseq-entity:: [[Logseq/Entity/Software/Option]]
see-also:: [[Kitty/Graphics/Protocol]]

- ### [`allow-passthrough`](https://man.openbsd.org/tmux#allow-passthrough)
	- A [[tmux]] pane option that lets a program in the pane send escape sequences straight to the outer terminal, wrapped as `\ePtmux;...\e\\`. The default is `off`.
	- `on` passes them only while the pane is visible; `all` passes them even when it is hidden.
	- Terminal images need it: [[nvim/Plugin/snacks.nvim]] and [[nvim/Plugin/image.nvim]] send [[Kitty/Graphics/Protocol]] images through it. snacks.nvim runs `tmux set -p allow-passthrough all` for its pane when it starts.
