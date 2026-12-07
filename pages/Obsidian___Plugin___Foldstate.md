logseq-entity:: [[Logseq/Entity/Software/Plugin]]
see-also:: [[Markdown/Q/Can-fold-state-live-in-the-Markdown-file-so-Obsidian-Logseq-and-Neovim-show-the-same-folds-and-write-them-back]], [[Obsidian/Q/Does Obsidian have a Collapse All feature, and can the collapse state live in the markdown?]], [[Logseq/Block/Attribute/collapsed]]

- # [Foldstate](https://github.com/samhopwell/obsidian-foldstate)
	- [[Obsidian]] community plugin that keeps heading folds in the note: folding an ATX heading appends `%% fold %%` to the heading line, unfolding removes it, and opening the note folds every marked heading again.
	- Plugin ID: `foldstate` · Author: Sam Hopwell (`samhopwell`) · MIT · [community directory listing](https://community.obsidian.md/plugins/foldstate)
	- Headings only, in Live Preview and Source mode. Lists, frontmatter and code blocks never get a marker. No settings and no commands.
	- Hides `%% fold %%` in the editor except on the line under the cursor; Reading view hides it as an Obsidian comment.
	- ## Analysis
		- [[Obsidian/Plugin/Foldstate/Security-Analysis]] reads version 1.0.3 from source.
		- [[Obsidian/Plugin/Foldstate/Trade-Offs-Against-a-Self-Written-Collapsed-Plugin]] compares its marker with Logseq's `collapsed:: true` for a plugin shared by Obsidian, Logseq and [[nvim]].
