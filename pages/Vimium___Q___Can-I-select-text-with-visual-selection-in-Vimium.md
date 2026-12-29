logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Vimium/Q/Why-did-Vimium-find-say-No-matches-for-text-that-is-on-the-page]]

- # In [[Vimium]], is there a way to select text using visual selection?
	- Asked [[2026-12-29 Tue]]. Codekiln runs Vimium 2.4.2.
	- ## [[AI Answer]]
		- **Short answer:** yes. `v` ([[Key/V]]) enters visual mode, `V` ([[⇧]] + [[Key/V]]) enters line-wise visual mode, and `y` ([[Key/Y]]) copies the selection. [[Answer/Official]] from the [philc/vimium README](https://github.com/philc/vimium/blob/v2.4.2/README.md), which lists `v` and `V`; the rest of this page is read from `content_scripts/mode_visual.js` at tag v2.4.2, because the README lists no motions.
		- **Enter and leave:**
			- `v` — visual mode. If text is already selected, such as a find match or something you dragged with the mouse, visual mode starts from that selection.
			- `V` ([[⇧]] + [[Key/V]]) — line-wise visual mode: every move keeps whole lines selected. This is Vimium's own "visual line mode" and exists in 2.4.2.
			- With no selection, `v` shows "No usable selection, entering caret mode..." and drops you into caret mode on the first visible paragraph of text, at least 50 characters long.
			- [[Key/Escape]] leaves either mode.
		- **Caret mode vs visual mode:**
			- Caret mode is a one-character cursor: each motion moves the cursor and selects nothing. Visual mode is a selection with an anchor where you started and a focus that the motions move.
			- `c` ([[Key/C]]) turns visual mode into caret mode, collapsing the selection to the caret. `v` in caret mode turns the caret back into a selection.
			- Caret mode is where `v` lands when nothing is selected. After a successful `n` or `N` find in caret mode, Vimium drops back into visual mode with the match selected.
		- **Motions** — they work in visual, caret and line modes, and a count repeats them, such as 3 before [[Key/W]]:
			- | Keys | Moves |
			  |---|---|
			  | `h` ([[Key/H]]) `l` ([[Key/L]]) | character left / right |
			  | `j` ([[Key/J]]) `k` ([[Key/K]]) | line down / up |
			  | `w` ([[Key/W]]) | forward to the start of the next word, Vim-style |
			  | `e` ([[Key/E]]) | forward by word, to its end |
			  | `b` ([[Key/B]]) | back by word |
			  | `(` ([[(]]) `)` ([[)]]) | sentence back / forward |
			  | `{` ([[{]]) `}` ([[}]]) | paragraph back / forward |
			  | `0` ([[0]]) `$` ([[$]]) | start / end of the line |
			  | `gg` ([[Key/G]] [[Key/G]]) `G` ([[⇧]] + [[Key/G]]) | top / bottom of the page |
			  | `aw` ([[Key/A]] [[Key/W]]) `as` ([[Key/A]] [[Key/S]]) | select the word / sentence |
		- **Selection keys:**
			- `o` ([[Key/O]]) swaps the selection's two ends, so you can extend from the other side.
			- `y` copies the selection to the clipboard, shows "Yanked N characters", and leaves visual mode.
			- `Y` ([[⇧]] + [[Key/Y]]) copies the current line.
			- `p` ([[Key/P]]) and `P` ([[⇧]] + [[Key/P]]) copy the selection and open it as a URL or search in this tab or a new tab.
		- **Starting from a find match:**
			- Press `/`, type the text, press [[Key/Enter]] to land on the match with it selected, then press `v`: visual mode starts with the match selected, and `l`, `e` or `$` extend it, then `y` copies.
			- Inside visual mode, `/` runs a find and returns to visual mode when the find ends; `n` ([[Key/N]]) and `N` ([[⇧]] + [[Key/N]]) jump to the next and previous match and select it. A miss shows "No matches for 'text'" and leaves the selection where it was.
		- **Does the `display: contents` find bug limit this?** Yes, at the start but not after it, as read from the source; I did not run it on the Omarchy manual.
			- Visual mode's `/`, `n` and `N` call the same `FindMode.execute` that [[Vimium/Q/Why-did-Vimium-find-say-No-matches-for-text-that-is-on-the-page]] found skips text inside `display: contents` elements. On such a page they say "No matches" for text that is plainly there, so starting a selection from a find match fails.
			- Caret mode picks its starting text with `getVisibleClientRect(element)` on the text's parent element. An element with `display: contents` has no box, so it has no client rects, and a text node directly inside one is skipped. Where the page's text is wrapped in such elements, bare `v` may start on a different paragraph than you expect, or find nothing.
			- The motions and `y` use the browser's own `Selection.modify`, so once a selection exists, they work on that text as usual. A mouse-drag selection followed by `v` also works.
			- The fix for find, [625404b2](https://github.com/philc/vimium/commit/625404b293875905fb3d6f5d4e9a22a764dee8f8), is on `master` but not released; the latest tag is v2.4.2.
		- **Newer than 2.4.2:** the 53 commits after v2.4.2 leave `mode_visual.js` unchanged apart from formatting. Two unreleased find changes touch how a match is left selected: "Find: leave a caret at the match, so it stays orange after n" and "Find: let the user type once they move find's caret". Their effect on visual mode isn't tested.
		- Sources: Vimium `README.md`, `content_scripts/mode_visual.js`, `content_scripts/mode_find.js` and `lib/dom_utils.js` at tag v2.4.2, and `mode_visual.js` at `master`, read with `gh api` on 2026-12-29.
