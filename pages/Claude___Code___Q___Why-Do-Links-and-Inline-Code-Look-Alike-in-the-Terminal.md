logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[tmux/Q/How can I open a link that Claude Code prints from tmux copy mode with the keyboard?]]

- # Why do links and inline code look alike in the [[Claude/Code]] terminal?
	- Observed with Claude Code 2.1.348 in [[tmux]] 3.8a, inside [[Ghostty]] 1.4.0 and [[WezTerm]] 20240203 on macOS, with a [[Catppuccin]] terminal palette, 2026-12-17.
	- ## The symptom
		- In a reply, a Markdown link and a word in backticks come out in nearly the same blue, and neither is underlined. Finding out whether a blue word is a link means entering tmux copy mode, scrolling up to it and pressing `O`, often to find nothing to open.
	- ## [[AI Answer]]
		- **Short answer:** Claude Code draws every link in the terminal's bright blue, palette slot 12, with no underline, and draws inline code in a fixed lavender, `#b1b9f9`. On a Catppuccin palette the two blues are close. Under the `dark-ansi` theme they are the same color. No Claude Code setting changes the link style, and a custom theme can't change the inline code color, so the fix has to come from the terminal's palette.
		- ### What Claude Code writes to the terminal
			- Read from `tmux capture-pane -e` on a private tmux server:
			- | Text | Escape codes | Color on screen |
			  | --- | --- | --- |
			  | Inline code, base theme `dark` | `38;2;177;185;249` | `#b1b9f9`, fixed |
			  | Inline code, base theme `dark-ansi` | `94` | palette slot 12 |
			  | Any link: Markdown, file path or bare URL | `94` inside an OSC 8 hyperlink, no underline | palette slot 12: `#aeccfc` in Ghostty, `#89b4fa` in WezTerm |
			- Ghostty and WezTerm underline an OSC 8 link only while the mouse hovers over it. Claude Code's full-screen renderer does the same, as its [2.1.296 changelog entry](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) says: "the link under the mouse pointer is now underlined to show it can be opened". In tmux copy mode nothing hovers, so nothing is underlined.
		- ### Why a custom theme doesn't help
			- Inline code takes its color from the theme's `permission` token, which also colors permission prompts. A custom theme in `~/.claude/themes/` can override `permission`, and the override reaches the prompts, but inline code keeps the base theme's value. A probe theme with a different `permission`, passed by `claude --settings`, left inline code at `#b1b9f9`. Only the theme's `base` moves it.
			- Reporters on [Markdown inline code (codespans) ignore custom theme overrides · Issue #73837 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/73837) traced the cause in the bundled code: the Markdown renderer looks up `permission` by the base theme's name in the built-in palettes, so the merged theme with its overrides never reaches it.
			- Links have no theme token at all. A [comment on #73837 from 2026-09-19](https://github.com/anthropics/claude-code/issues/73837) quotes the renderer choosing ANSI `blue` for light themes and `blueBright` for dark ones. `dark-ansi` maps `permission` to `blueBright` too, which is why code and links share one color there.
		- ### How Codex and Copilot compare
			- [[Codex/CLI]] 0.178.0 and [[GitHub/CoPilot/CLI]] 1.0.128 both underline links and give inline code a color of its own.
	- ## What was tried
		- A custom theme overriding `permission`: no change to inline code.
		- The `dark-ansi` base: inline code follows the terminal palette, and it becomes the same color as links.
		- Claude Code's settings, `/config` and `/theme`: none of them restyle or underline links.
		- The terminal: neither Ghostty nor WezTerm has an option to underline OSC 8 links all the time.
	- ## The workaround in the dotfiles
		- [codekiln/dotfiles#565 give links their own colour and list a pane's links on prefix u](https://github.com/codekiln/dotfiles/pull/565) does two things:
			- It sets palette slot 12 to Catppuccin sky, `#89dceb`, in Ghostty and WezTerm. Links turn cyan, and inline code stays lavender. Any other program that uses bright blue turns cyan too.
			- `prefix u` opens a tmux menu of the OSC 8 links in the pane, newest first, and `1` opens the newest. A pane with no links says so. This replaces copy mode, a scroll and `O` with three keys.
	- ## Prior art
		- Inline code ignoring theme overrides is well reported. Links that look like other text have been reported several times. One comment, on #73837, has seen links and inline code come out in the same color, but no issue reports that collision on its own.
		- ### Inline code ignoring custom theme overrides
			- [Markdown inline code (codespans) ignore custom theme overrides — make the color themeable · Issue #73837 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/73837): open since 2026-07-03, labeled `bug` and `area:tui`, with 29 👍 and a dozen comments reproducing it from 2.1.199 to 2.1.337 on macOS, Linux and Windows. A maintainer closed a later report as its duplicate, so this is where the discussion lives.
			- [Custom theme overrides silently ignored for markdown-rendered slots · Issue #52465 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/52465): the earliest report, 2026-04-23 on 2.1.118. An inactivity bot closed it as not planned on 2026-07-13.
			- [Custom theme overrides not applied to inline code and file paths in markdown output · Issue #98920 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/98920) and [Custom theme overrides are ignored for inline code in replies · Issue #107104 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/107104): closed by a maintainer as duplicates of #73837, in October and November 2026.
			- [Custom theme overrides for permission … silently ignored by the markdown renderer for inline code · Issue #61464 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/61464): closed by a bot as a duplicate of #52465.
			- [Inline code color not customizable in custom themes · Issue #117596 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/117596): open since 2026-12-15, a one-line report sent from Claude Code's feedback command.
			- [Theme tokens for Markdown elements (headings, bold, inline code) in assistant output · Issue #93535 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/93535): open since 2026-09-11. It asks for theme tokens for every Markdown element, `markdownInlineCode` and `markdownLink` among them, and points to Codex as the example to follow.
		- ### Links and inline code in the same color
			- A [comment on #73837 from 2026-10-15](https://github.com/anthropics/claude-code/issues/73837), on 2.1.300 under Ghostty, says "inline code and links in assistant replies stay the built-in dark lavender `rgb(177,185,249)`" with a custom theme active. That differs from the measurement above, where links are `94` under the `dark` base, but it is the one report of the two looking the same.
		- ### Links with no visual style
			- [Always underline (or allow styling) markdown link labels in the TUI · Issue #111407 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/111407): open since 2026-11-20, on Ghostty. It says other text in Claude Code is also blue, so links don't stand out, and asks for an underline or a link style token. A bot marked it stale on 2026-12-07, so it closes about 2026-12-21 unless someone comments.
			- [Add a theme token for hyperlink/link text styling · Issue #80185 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/80185): the same request from 2026-07-22. An inactivity bot closed it as not planned on 2026-10-10 with no maintainer reply.
			- [Visual regression: links indistinguishable from text, reduced font size, missing callout highlighting · Issue #48500 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/48500): 2026-04-15, links and body text in the same blue. Closed as a duplicate.
			- [Terminal: no inline images, clickable text not consistently marked … · Issue #87438 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/87438): 2026-08-17 in iTerm2. Among other things it says a backticked path is blue while a clickable plain path looks like ordinary text, so color doesn't tell what is clickable. Closed as not planned by an inactivity bot.
			- [Use ANSI palette indices instead of hardcoded RGB for markdown rendering · Issue #45832 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/45832): 2026-04-09, links and headers drawn in fixed RGB that ignored the terminal palette. Closed as a duplicate; links now use palette slot 12.
			- [Allow disabling or recoloring autolink ANSI in chat output · Issue #55931 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/55931) and [Markdown hyperlinks (blue) are unreadable on dark terminal backgrounds · Issue #34065 · anthropics/claude-code](https://github.com/anthropics/claude-code/issues/34065): about links being too dark to read, both closed as duplicates. Claude Code 2.1.139 fixed that: "hyperlinks using unreadable dark navy on dark themes — they now adapt to the active theme."
		- ### Changelog
			- Claude Code's [CHANGELOG.md](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md), read through 2.1.351, adds custom themes in 2.1.118 and fixes several overrides that were ignored, such as diff colors and the effort badge. 2.1.348 added `Ctrl+]` to open the link under a cursor in the full-screen renderer. No entry through 2.1.351 fixes inline code overrides or adds a link style.
		- ### Outside GitHub
			- A ChatGPT Deep Research search of Reddit, Hacker News and blogs on 2026-12-17 found complaints that Claude Code's output is harder to scan than Codex's, and none about links and inline code looking alike. (secondary: an AI search summary)
	- ## What's still unreported
		- The collision itself: with the `dark-ansi` base, inline code and links are written with the same escape code, `94`, so they can't be told apart by any terminal palette. With the `dark` base they differ, but only by a lavender against a light blue.
		- Either fix upstream would end it: a link underline or link token, asked for in #111407, or inline code overrides that work, tracked in #73837. #111407 is the only open request for a link style, and its stale label closes it about 2026-12-21. #73837 has a dozen reproductions already.
	- ## Draft comment for #111407
		- Not posted.
		- ~~~markdown
		  This still applies on 2.1.348, and with the `dark-ansi` theme links can't be told apart from inline code at all.
		  
		  Measured on Claude Code 2.1.348 in tmux 3.8a (Ghostty 1.4.0 and WezTerm 20240203, macOS) by reading the escape codes with `tmux capture-pane -e`:
		  
		  | Text | Base `dark` | Base `dark-ansi` |
		  | --- | --- | --- |
		  | Inline code | `38;2;177;185;249` (`#b1b9f9`) | `94` |
		  | Any link (Markdown, file path, bare URL) | `94` inside OSC 8, no underline | `94` inside OSC 8, no underline |
		  
		  Under `dark-ansi` both are SGR 94, so no terminal palette can separate them. Under `dark` they differ only by a lavender against the terminal's bright blue, which on a Catppuccin palette is `#89b4fa` and close to `#b1b9f9`.
		  
		  A custom theme can't fix it from either side: links have no theme token, and inline code ignores a theme's `overrides` (#73837). Codex CLI 0.178.0 and Copilot CLI 1.0.128 both underline links.
		  
		  The workaround I use is to set the terminal's palette slot 12 to a color nothing else uses, which turns every link that color. A link underline, or a link token as asked above, would make it work without changing the terminal.
		  
		  -- AI(harness="Claude Code", model="claude-opus-5-5", search="Claude Code links vs inline code prior art")
		  ~~~
