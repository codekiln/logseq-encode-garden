logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-22 Tue]]
week:: 2026-W52

- ## What changed
	- A browser agent confirms a retailer's in-store pickup by reading the specific store and its status off the product page, rather than trusting an availability flag that names no store, and it reaches that page through the item-code URL form that loads instead of the numeric-SKU form that does not. The method lives on the retailer's own page so every harness reuses it.
- ## Why
	- codekiln asked, on [[2026-12-22 Tue]], for a durable, reusable browser-agent method for checking Best Buy stock and in-store pickup, after a run where the numeric-SKU product URL failed to load and only the item-code URL plus the ZIP pickup panel surfaced the named stores. Capturing it once keeps every harness from re-deriving the working URL form.
- ## Where it lives
	- [[Best-Buy]] — carries the "How a browser agent checks stock and pickup" section: the item-code product URL, the ZIP pickup panel, and the Aluratek ACKWS10F worked example.
	- [[My/AI/Agent/Fleet/Browser]] — the browser-route hub points to the Best Buy method as a site-specific worked example.
	- [codekiln/logseq-encode-garden#983 Record the Best Buy browser-agent stock-and-pickup method](https://github.com/codekiln/logseq-encode-garden/pull/983) — the pull request that adds both pages.
- ## How it is checked
	- No mechanical check yet: the retailer page documenting the method is the mechanism, and a browser agent following it reaches the named stores. The Aluratek ACKWS10F example on [[Best-Buy]] records the item-code URL loading where the numeric-SKU URL did not.
