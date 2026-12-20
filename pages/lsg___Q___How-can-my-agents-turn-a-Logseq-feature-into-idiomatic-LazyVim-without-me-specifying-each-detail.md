logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[My/Pref/Dev/Tool/logseq-gardener/Parity-With-Logseq]], [[Person/codekiln/GitHub/logseq-gardener/Project/Neovim Compatibility Loop]]

- # How can my [[Agent/System]] turn a native [[Logseq]] feature into what is idiomatic in [[LazyVim]] without me specifying each detail?
	- Asked [[2026-12-20 Sun]] in [[lsg/Log/26/12/20-Sun]], about pasting an image from the clipboard into `assets/`: "i want to know how my [[Agent/System]] can converge on features like this without me having to specify every last little translation of a native logseq applciation feature into how it manifests in a way that's considered idiomatic for someone like [[Person/Dusty Phillips]] (a person that knows a lot about [[LazyVim]])."
	- ## [[AI Answer]]
		- **Short answer:** most of the defaults already exist and were enough to write the paste-image issue without asking you anything. Two pieces are missing: an inventory of Logseq Desktop's features that agents work through, and a written rule that says how a Logseq feature becomes a LazyVim one. With both, a log line like "paste images like Logseq does" is a complete request, and you only write down where you want something different from Logseq.
		- ## What agents already default to
			- **Logseq's behaviour first.** lsg matches Logseq 0.10.15's app by default, and a preference of yours is a setting that is off by default, per [[My/Pref/Dev/Tool/logseq-gardener/Parity-With-Logseq]]. lsg's [logseq-parity rule](https://github.com/codekiln/logseq-gardener/blob/main/.rulesync/rules/logseq-parity.md) makes each requirement cite Logseq's source at the `0.10.15` tag.
			- **LazyVim's conventions.** lsg's [goals rule](https://github.com/codekiln/logseq-gardener/blob/main/.rulesync/rules/goals.md) says: follow LazyVim's conventions, use LazyVim's keys for standard LSP features, and give every new key a which-key name and no clash with LazyVim or its extras. The plugin spec tests the clash rule ("Default keys meet no LazyVim key" in [neovim-plugin/spec.md](https://github.com/codekiln/logseq-gardener/blob/main/openspec/specs/neovim-plugin/spec.md)).
			- **Dusty Phillips's lens.** The same goals rule names [[LV4AD]] as the model: design what a person can learn and remember, give each key a mnemonic, and treat a hard-to-remember feature as a design bug.
			- **Defaults good enough to use unchanged,** installed in a few lines, with no Lua in your dotfiles, per the goals rule.
			- These four were enough for [logseq-gardener#1298 · Paste an image from the clipboard into assets/ with a link, as Logseq does](https://github.com/codekiln/logseq-gardener/issues/1298): v1 copies Logseq's file name and link from its source, puts the key under `<localleader>` with a mnemonic and no LazyVim clash, looks at how [img-clip.nvim](https://github.com/HakonHarnes/img-clip.nvim) reads the clipboard, and lists your page-named assets and B2 upload as later options.
		- ## What is missing
			- ### An inventory to work through
				- Nobody had listed "paste an image" as a gap, so it waited for you to notice it. [logseq-gardener#955 · Audit what Logseq Desktop can do that Neovim with lsg can't](https://github.com/codekiln/logseq-gardener/issues/955) is that inventory: one docs page per Logseq Desktop feature, saying what Logseq does with a source link, what lsg does today, and a plan for each gap. It is open and not started.
				- Once it exists, the parity loop's *Define* step reads it instead of waiting for your log, and its *Prioritize* step ranks gaps by how often the action shows up in your journals, as [logseq-gardener#1004 · Parity loop: converge on real user journeys](https://github.com/codekiln/logseq-gardener/issues/1004) set up.
			- ### A translation rule
				- The goals rule says *follow LazyVim's conventions* but not what a given kind of Logseq feature becomes. A rule in lsg's `.rulesync/rules/` would let any agent apply the same translation by default:
				- | Logseq has | LazyVim gets |
				  |---|---|
				  | a keyboard shortcut | Vim's own key when Vim already does it, such as `>>` or `zc`; otherwise a buffer-local key under `<localleader>` with a which-key name and a mnemonic, plus a `:Lsg` subcommand |
				  | a menu, dialog or search box | a snacks picker through `vim.ui.select`, or a command line with completion |
				  | the right sidebar or a references panel | a split or the quickfix list |
				  | an action that writes to the file, such as `collapsed::` or `id::` | a server command in `lsg lsp`, so the edit lives in Rust and every editor gets it |
				  | an operating-system integration, such as the clipboard | the approach of the plugin LazyVim users already use for it, credited, before code of lsg's own |
				  | a setting in `config.edn` | the same setting, read from `config.edn` |
				- An agent that finds a case the table doesn't cover adds a row in its pull request, so the rule grows with each feature.
			- ### A ledger of where you differ from Logseq
				- The *Decision* sections of [[My/Pref/Dev/Tool/logseq-gardener/Parity-With-Logseq]] already record where you want something other than Logseq's behaviour, such as the Hierarchy rows. Naming an asset after its page and uploading it to B2 belong there as decisions once you want them. An agent then builds each as an option, off by default, turned on in your dotfiles.
		- ## The mechanism, put together
			- Agents take the next gap from the #955 inventory, write v1 from Logseq's source, translate it with the rule above, and check it against the goals rule's LazyVim and learning tests. You only write a *Decision* when you want to differ from Logseq.
			- Neither the inventory nor the translation rule exists yet. Starting #955, and adding the translation rule to lsg's `.rulesync/rules/` in the same work, is the next step.
