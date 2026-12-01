alias:: [[c74/M4L/.amxd]]

- **Purpose**: Max for Live Device (custom patch).
- **Format**: JSON with a non-JSON binary header.
	- A frozen device stores a collective instead: after the `ptch` chunk comes `mx@c`, not `{`, then the device's files back to back, uncompressed, and a `dlst` directory of them at the end. [[Ableton/Live/ProducerPal]] is stored that way: 24 files, all plain text, read on [[2026-12-01 Tue]].
- **Git**: Store; configure Git diff driver to skip header (e.g. `awk '(NR>1)'`). This exposes JSON for readable diffs.
	- Used as a clean filter, `awk 'NR>1'` drops a line from the device on every commit. The devices in [[Person/codekiln/GitHub/alits]] lost their `ampf` header that way. A filter that stores a device as text and rebuilds it exactly is on [[Ableton/Live/Idea/Store-Ableton-in-the-Garden/Plan/Discussion/Analysis/Opus/26/12/01/0547 ET Store own devices as text through a filter and leave third-party frozen devices in the User Library]].
- **See Also**: [[Person/Zack Steinkamp/blog/posts/2022-02-15-git-diff-amxd-max]]