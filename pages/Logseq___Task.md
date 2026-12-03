see-also:: [[Logseq/Block]]

- A Logseq task is a block whose first word is a marker: `TODO`, `DOING`, `DONE`, `LATER`, `NOW`, `WAITING` or `CANCELED`. A priority, `[#A]`, `[#B]` or `[#C]`, can follow the marker.
- Logseq's "Toggle TODO" shortcut, `mod+enter`, steps a block from no marker to `TODO`, then `DOING`, then `DONE`, then back to no marker. Without `:preferred-workflow :todo` in `logseq/config.edn`, the steps are `LATER`, `NOW` and `DONE`.
- Unless `logseq/config.edn` sets `:feature/enable-timetracking? false`, Logseq writes a `CLOCK:` line under the block when a task starts and when it ends.
- In Neovim, the `lsg.cycleTask` command of `lsg lsp` takes the same step. [[My/Dotfiles]] runs it as `:LsgTask` and binds it to `<leader>t`.
