logseq-entity:: [[Logseq/Entity/Software/Project]]

- # [Fcitx5](https://fcitx-im.org/wiki/Fcitx_5)
	- [fcitx/fcitx5](https://github.com/fcitx/fcitx5) — 2,666 [[GitHub/Star]]s as of [[2026-12-20 Sun]]
	- An input method framework: a program that sits between the keyboard and the focused window and hands the window finished text instead of raw keys. It is built for typing languages like Chinese or Japanese, where several keystrokes compose one character, and other programs can use it to commit text into any window.
	- Written in [[c++]].
	- On [[Wayland]] a window receives that text through the compositor's text-input protocol, or through a GTK or Qt input module; [Using Fcitx 5 on Wayland](https://fcitx-im.org/wiki/Using_Fcitx_5_on_Wayland) says which to use where.
	- [[Omarchy]] starts it with the session (`fcitx5 --replace`). [[Superwhisper]] commits each dictation through it: `superwhisper doctor` reports `text commit: fcitx5 addon 3`. A terminal such as [[Ghostty]] passes that text on to [[tmux]] and Neovim as typed keys, which is why Neovim must be in insert mode: [[LazyVim/Q/How-do-I-dictate-into-LazyVim]].
