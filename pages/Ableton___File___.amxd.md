alias:: [[c74/M4L/.amxd]]

- **Purpose**: Max for Live Device (custom patch).
- **Format**: JSON with a non-JSON binary header.
	- A frozen device can store its patch compressed instead: after the `ptch` chunk comes `mx@c`, not `{`. [[Ableton/Live/ProducerPal]] is stored that way, measured [[2026-11-29 Sun]].
- **Git**: Store; configure Git diff driver to skip header (e.g. `awk '(NR>1)'`). This exposes JSON for readable diffs.
- **See Also**: [[Person/Zack Steinkamp/blog/posts/2022-02-15-git-diff-amxd-max]]