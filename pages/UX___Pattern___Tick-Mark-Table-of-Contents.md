logseq-entity:: [[Logseq/Entity/UX/Pattern]]
see-also:: [[UX/Pattern/Feature Version Support]]

- # Tick-Mark Table of Contents
	- An article's table of contents drawn as a column of short horizontal dashes in the margin, one dash per heading. The dashes stay bare until a reader needs a title: the current section's dash is longer and colored with its title shown, and pointing at any other dash shows that heading's title.
	- The current-section highlight is the part usually called a scrollspy, after [Bootstrap's component of that name](https://getbootstrap.com/docs/5.3/components/scrollspy/). No single name for the whole pattern is in wide use.
	- ## Example
		- [The bitter lesson for agent memory](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory), a post on the Hatchery blog dated 2026-12-02.
		- ![Tick-mark table of contents beside a Hatchery blog post: a column of short grey dashes, one per heading, with the top dash longer and the label Introduction in blue beside it](../assets/.remote/logseq-encode-garden/UX___Pattern___Tick-Mark-Table-of-Contents___Asset___Image___Current-Section.png)
			- [[UX/Pattern/Tick-Mark-Table-of-Contents/Asset/Image/Current-Section/png]]: the reader is at the top, so Introduction is the current section.
		- ![Tick-mark table of contents with the pointer over the third dash: the label Encoding experience appears beside it, and the Introduction label is hidden while its dash stays blue](../assets/.remote/logseq-encode-garden/UX___Pattern___Tick-Mark-Table-of-Contents___Asset___Image___Hover-Title.png)
			- [[UX/Pattern/Tick-Mark-Table-of-Contents/Asset/Image/Hover-Title/png]]: pointing at a dash shows its title and hides the current section's title, whose dash stays blue.
	- ## When to use it
		- A long article with many headings, read on a wide screen, where a full text outline would compete with the article for attention.
		- The dashes show at a glance how many sections there are, how deep they nest, and how far through the article the reader is.
		- A reader who wants a section's name must point at its dash, so the pattern suits headings people scan rarely. When readers jump between sections often, a visible text outline serves them with less effort.
	- ## Behavior
		- One dash per heading. The post's level-2 headings get a 16px dash and its level-3 headings an 8px dash, so the column reads as an outline. A synthetic "Introduction" entry at the top stands for the text before the first heading.
		- The current section's dash grows (20px for level 2, 12px for level 3), turns blue, and shows its title beside it.
		- Pointing at a dash, or focusing it with the keyboard, darkens it and shows its title. While another dash is pointed at, the current section's title hides so two titles never overlap; its dash stays blue.
		- Clicking a dash jumps to that heading and updates the address bar's `#fragment`. The Introduction entry scrolls smoothly to the top instead.
		- The current section updates as the reader scrolls: it is the last heading whose top has passed under the sticky header. At the bottom of the page the last heading becomes current, even when it never reaches the top.
		- The column is sticky, so it stays in view for the whole article.
	- ## Narrow screens and touch
		- The dashes appear only when the browser reports a mouse or trackpad that can hover (`hover: hover` and `pointer: fine`) and the window is at least 801px wide.
		- On a touch screen, or between 761px and 800px wide, the same links show as a plain text outline: full titles, a thin left border, and level-3 headings indented.
		- At 760px and below the blog hides the whole side column, outline included. A phone reader gets no table of contents.
	- ## How it is built
		- Markup: a `<nav class="page-outline article-outline" aria-label="On this page">` holding one `<a href="#heading-id" data-depth="2|3">` per heading, each wrapping its title in a `<span>`. The current link carries `aria-current="location"`.
			- ~~~html
			  <nav class="page-outline article-outline" aria-label="On this page">
			    <a href="#" data-depth="2" aria-current="location"><span>Introduction</span></a>
			    <a href="#a-survey-of-memory-systems" data-depth="2"><span>A survey of memory systems</span></a>
			    <a href="#encoding-experience" data-depth="3"><span>Encoding experience</span></a>
			  </nav>
			  ~~~
		- The headings come from the post's Markdown source at build time: every `##` and `###` line outside a code fence, slugged into the same ids the rendered headings carry.
		- Dash: each link's `::before` pseudo-element, 1.5px tall, its width set by `data-depth` and `aria-current`, with a 0.2s transition on width, color and opacity.
		- Title: the `<span>` is absolutely positioned 32px right of the dash with `opacity: 0` and `pointer-events: none`. The CSS sets it to `opacity: 1` for `:hover`, `:focus-visible` and `[aria-current=location]`. A `:has()` rule on the nav hides the current title while any other link is hovered or focused.
			- ~~~css
			  .article-outline > a::before { content: ""; width: 16px; height: 1.5px; background: var(--faint); opacity: .55; }
			  .article-outline > a[data-depth="3"]::before { width: 8px; }
			  .article-outline > a[aria-current=location]::before { width: 20px; background: var(--reading-accent); opacity: 1; }
			  .article-outline > a > span { position: absolute; left: 32px; opacity: 0; pointer-events: none; }
			  .article-outline > a:is(:hover, :focus-visible) > span,
			  .article-outline > a[aria-current=location] > span { opacity: 1; }
			  .article-outline:has(> a:is(:hover, :focus-visible)) > a[aria-current=location]:not(:hover, :focus-visible) > span { opacity: 0; }
			  ~~~
			- Condensed from the site's stylesheet; the real rules sit inside `@media (hover: hover) and (pointer: fine) and (width >= 801px)`.
		- Each link is 12px tall and as wide as the column, so the pointer target is a full-width strip, not the thin dash.
		- Current section: a React hook finds each heading element, then recomputes on `scroll`, `resize`, `hashchange` and `popstate`, and whenever an `IntersectionObserver` reports a heading crossing the viewport. It batches the work into one `requestAnimationFrame` per frame. A heading counts as passed when its `getBoundingClientRect().top` is at or above its own `scroll-margin-top` (84px), the same offset that keeps a jumped-to heading clear of the sticky header.
	- ## Accessibility
		- The `<nav>` with `aria-label="On this page"` gives screen readers a named landmark.
		- Every dash is a real link with its full title as text. The title is hidden with `opacity`, not `display: none`, so screen readers still read every title.
		- `aria-current="location"` marks the current section for screen readers as well as for the CSS.
		- Tab reaches every dash in order. A focused dash shows its title and a 2px outline across the column's width.
		- Gaps:
			- The level-2 and level-3 structure exists only in dash length. The links sit flat in one `<nav>`, not in nested lists, so a screen reader hears no nesting.
			- At 12px tall, each link is below the 24px minimum target size in [WCAG 2.2 success criterion 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html). The criterion's spacing exception may not cover links stacked with no gap between them.
	- ## Related
		- [[UX/Pattern/Feature Version Support]], another documentation navigation pattern.
