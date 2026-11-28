alias:: [[Ableton/File/.agr]]

- **Purpose**: Groove File (timing/humanization template).
- **Format**: plain XML or Live's binary format; none are gzip.
	- On [[2026-11-28 Sat]], the Core Library of Live 12 Suite on codekiln's Mac held 219 `.agr` grooves. 116 are uncompressed XML starting `<?xml`, saved by Live 10.1 to 11.3. 103 start with the hex signature `ab1e5678`, which `file` reports as `data`. `gzip -t` rejects all 219. The User Library and the installed Factory Packs held no `.agr` files.
	- In `Grooves/`, the binary grooves fill `Swing/Logic` and `Swing/Notator`. `Swing/MPC`, `Percussion`, `Style` and `Utility` hold both formats; `Swing/Basic` and `Swing/SP 1200` hold only XML.
- **Git**: store as is, outside any gzip filter. The XML grooves diff as text; the binary ones don't.
