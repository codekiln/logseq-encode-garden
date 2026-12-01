logseq-entity:: [[Logseq/Entity/Software/Project]]
tags:: [[Terminal/Emulator]], [[Rust]]
created-by:: [[Person/Wez Furlong]]
date-created:: [[2018]]
see-also:: [[Terminal/Comparison]], [[Ghostty]]

- # [WezTerm](https://wezterm.org/)
	- Source repository: [wezterm/wezterm](https://github.com/wezterm/wezterm). [[GitHub/Star]]: 29,764 (checked 2026-12-01).
	- Cross-platform GPU-accelerated terminal emulator.
	- Written in [[Rust]].
	- Created and primarily maintained by [[Person/Wez Furlong]]
	- Known for exceptional image protocol support and a Lua-based configuration system
	- ## Platform
		- macOS, Linux, and Windows
	- ## Language
		- [[Rust]]
	- ## Image Protocol
		- Supports both [[iTerm2/Image/Protocol]] and [[Kitty/Graphics/Protocol]]
		- One of the most complete image protocol implementations of any terminal
		- Relevant for tools like [[yazi]] that display inline images
	- ## Nix
		- Available in nixpkgs as `pkgs.wezterm`
		- Idiomatic home-manager module: `programs.wezterm`
			- ~~~nix
			  programs.wezterm = {
			    enable = true;
			    extraConfig = ''
			      return {
			        font = wezterm.font("JetBrains Mono"),
			        color_scheme = "Catppuccin Mocha",
			      }
			    '';
			  };
			  ~~~
		- `font` uses [[JetBrains/Font/Mono Nerd]].
		- `color_scheme` uses [[Catppuccin]]; see [[Catppuccin]] for flavors and other tools.
	- ## Notable Features
		- Lua-based configuration (`.wezterm.lua`)
		- Built-in multiplexer (tabs, splits, panes) — no tmux required
		- SSH multiplexer support
		- Extensive image protocol support
		- Fallback fonts and font shaping via HarfBuzz
	- ## How codekiln uses it
		- codekiln uses WezTerm on macOS and [[Windows]], with a configuration kept close to the [[Ghostty]] one, because Ghostty has no Windows build.
		- On macOS, [[Brew]] installs it from `cask "wezterm"` in the dotfiles' `chezmoi/Brewfile`, and [[chezmoi]] deploys [dotfiles/chezmoi/dot_config/wezterm/wezterm.lua](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_config/wezterm/wezterm.lua) to `~/.config/wezterm/wezterm.lua`. Comments in that file name each place where it differs from Ghostty's.
		- On Windows, WezTerm reads the same file from `%USERPROFILE%\.config\wezterm\wezterm.lua`. Installing it there through WinGet (`wez.wezterm`) is [dotfiles issue #220 — Manage Windows apps through WinGet from WSL dotfiles](https://github.com/codekiln/dotfiles/issues/220).
		- Added in [dotfiles issue #237 — Install WezTerm on macOS with Homebrew, with a configuration close to Ghostty's](https://github.com/codekiln/dotfiles/issues/237).
