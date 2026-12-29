logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Vimium]]

- # Why did [[Vimium]] find say "(No matches)" for `Text` when the page plainly shows it, such as on the Omarchy manual?
	- Asked [[2026-12-29 Tue]] on [Coming From Mac or Windows](https://omarchy.org/manual/coming-from-mac-or-windows/) in [[Omarchy]]'s Chrome, after pressing `/` and typing `Text`. The bar read `(No matches)`, though the page has "Text Extraction & Dictation" in the sidebar and "TextEdit / Notepad" in a table. Vimium 2.4.2.
	- ## [[AI Answer]]
		- **Short answer:** it is a Vimium bug, not your search. Vimium's find skips every element that a site's stylesheet sets to `display: contents`, and the whole manual article sits inside two such elements. Smartcase was not the cause: `Text` with a capital makes the search case-sensitive, and the page holds that exact casing.
		- **What the page does** — the manual is built with Astro. Its article is wrapped in `<astro-island>` and `<astro-slot>` elements, which the stylesheet sets to `display: contents`. Read in the live page: `TextEdit / Notepad` has 15 ancestors, and two of them, the `astro-island` around `<main>` and the `astro-slot` around the chapter, are `display: contents`. Chrome's own find ignores this, so `window.find('TextEdit')` found it.
		- **What Vimium does** — in v2.4.2, `getAllTextNodes()` in `content_scripts/mode_find.js` walks the page and descends into an element only if `node.checkVisibility()` is true or its inline `style.display` is `contents`. An element with `display: contents` has no box, so `checkVisibility()` is false. The inline check catches only a `style="display: contents"` attribute, not a stylesheet rule. Run on the live page, that walk reached 2 text nodes and none held `Text`.
		- **Make it work now:**
			- Use Chrome's find, [[⌃]] + [[Key/F]]. It reads the page's real rendering and finds both hits.
			- Vimium has no setting for this. Its exclusion rules would turn Vimium off on the site, which loses every other key, so they are not a fix.
			- Vimium's find skips text that is only in a hidden element in any case; this page's hidden mobile menu is one such place.
		- **Upstream:** already reported and fixed, but not released.
			- [philc/vimium#4561 "Enter find mode" cannot find what Ctrl+F can](https://github.com/philc/vimium/issues/4561), closed 2026-11-27. The maintainer's comment says the fix, commit [625404b2 Find text inside stylesheet-defined display: contents elements](https://github.com/philc/vimium/commit/625404b293875905fb3d6f5d4e9a22a764dee8f8), "will ship in the next release".
			- That commit is 53 commits ahead of the latest tag, v2.4.2, so the Chrome Web Store build is still affected. Update Vimium once a release after 2.4.2 appears.
			- Earlier, [#4492 Find mode doesn't work inside elements with display property set as contents](https://github.com/philc/vimium/issues/4492) fixed only the inline-style case, which is why the bug survived for sites like this one.
		- Sources: Vimium `mode_find.js` at tag v2.4.2 and at `master`, read with `gh api`; the DOM of the manual page, inspected in Chrome on 2026-12-29.
