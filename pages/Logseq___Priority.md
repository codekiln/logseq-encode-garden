see-also:: [[Logseq/Task]]

- A Logseq priority is `[#A]`, `[#B]` or `[#C]` in a block's first line, after its task marker and after the `#` marks of a heading, as in `- TODO [#A] Pear tart`. `A` is the highest.
- Logseq's `/A`, `/B` and `/C` commands write the priority into the block, replacing one it has.
- In Neovim, the `lsg.setPriority` command of `lsg lsp` does the same. [[My/Dotfiles]] runs it as `:LsgPriority` and binds it to `<leader>pa`, `<leader>pb` and `<leader>pc`.
