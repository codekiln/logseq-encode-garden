logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Vimium/Q/Can-I-select-text-with-visual-selection-in-Vimium]], [[Readwise/Keyshort/Save-the-Page-to-Reader]]

- # Can I make a [[Readwise]] highlight on an ordinary web page with no mouse, using [[Vimium]]?
	- Asked [[2026-12-29 Tue]]. Not in [[Readwise/Reader]]'s own reading view: on the open web page, in Chrome, with the Readwise Highlighter extension (0.18.4 here).
	- ## [[AI Answer]]
		- **Short answer:** probably yes, in four steps, but I did not run it live, because it would have saved a highlight to your Readwise account. Select with Vimium, leave visual mode with the selection kept, open Chrome's context menu from the keyboard, and pick "Highlight and Save to Reader". Nothing in Readwise's docs describes this; it is read from the installed extension's code and Vimium's source.
		- **The keystrokes:**
			- 1. Make a real selection: `/` (find), type the words, [[Key/Enter]]. The match is selected.
			- 2. `v` ([[Key/V]]) to start visual mode from that match, then extend with `e` ([[Key/E]]), `w` ([[Key/W]]), `$` ([[$]]) or `)` ([[)]]).
			- 3. [[Key/Escape]] to leave visual mode. Vimium keeps the selection when visual mode was started from an existing selection, which the find match was.
			- 4. [[⇧]] + `F10` (or the Menu key) opens Chrome's context menu at the selection. Arrow down to **Highlight and Save to Reader**, then [[Key/Enter]].
		- **Why it can work:**
			- The extension's right-click item for selected text is titled "Highlight and Save to Reader" (`id: "highlight-text-selection"`, context `selection`), in the installed extension's `background/index.js`. Its click handler messages the page script `highlight-selection-context-menu-item-clicked`. It makes no mouse assumption: Chrome shows it for any selection, however it was made.
			- Vimium's visual mode moves the page's real DOM selection with `Selection.modify` ([[Vimium/Q/Can-I-select-text-with-visual-selection-in-Vimium]]), so it is a selection the context menu can see.
			- A selection is kept on leaving visual mode only if one existed when visual mode started: `shouldRetainSelectionOnExit` in `content_scripts/mode_visual.js` at v2.4.2 is `userLaunchedMode && selection.type === "Range"`. Starting with `v` on nothing goes through caret mode and collapses the selection on exit, so start from a find match, or from a mouse selection.
		- **Why not simply select and wait, as with the mouse:** Reader's auto-highlighting, which turns a selection into a highlight at once, is driven by `pointerup` and `contextmenu` events in the extension's page script. A keyboard selection fires neither, so nothing is saved until you ask through the menu.
		- **Pitfalls:**
			- Visual mode sets `suppressAllKeyboardEvents: true`, so Vimium swallows [[⇧]] + `F10` while visual mode is on. Press [[Key/Escape]] first.
			- The popover's "Create highlight" button is labelled with the shortcut `h` ([[Key/H]]). In Vimium `h` scrolls left and Vimium sees keys first, so don't count on it; I did not check where that popover shows on a plain page.
			- Chrome offers extension shortcut slots only for the extension's declared commands. This one declares just `_execute_action`, [[Key/Alt]] + [[Key/R]], which saves the page to Reader and starts the highlighter. So the highlight command itself cannot be bound at `chrome://extensions/shortcuts`.
			- The menu item is hidden on pages where the extension is excluded, such as Reader itself.
		- **Not tried:** the four steps end to end. To test: do it on a throwaway page and delete the saved document in Reader afterwards.
		- Sources: [Readwise: Highlights, Tags, and Notes](https://docs.readwise.io/reader/docs/faqs/highlights-tags-notes) for `Alt + R`, the optional open-web highlighter and auto-highlighting; the [Chrome Web Store listing](https://chromewebstore.google.com/detail/readwise-highlighter/jjhefcfhmnkfeepcpnilbbkaadhngkbi); the extension's own `manifest.json`, `background/index.js` and `injection/index.js` as installed in Chrome; Vimium `content_scripts/mode_visual.js` at tag v2.4.2, read with `gh api` on 2026-12-29.
