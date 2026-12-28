see-also:: [[My/Principle/Dispel Ambiguity]], [[My/Principle/Referential-Transparency]], [[My/Pref/Naming/Sequences-Sort-in-the-Order-They-Happen]], [[My/Pref/Dev/Naming/Development-Asset]]

- Name a tool, task, skill or page after a word that is rare across my repositories, so a search for the name finds that thing and little else. Think of it as tf-idf: a word that appears everywhere, such as "command", "codekiln", "tmux", "type" or "hand", tells a search nothing. A plain-English word that is nearly unique, such as "prefill" or "unsent", tells it everything.
- # How to choose
	- List a few plain-English words that say what the thing does.
	- Count each one across my repositories before you choose: `rg -c -i -w <word> "$(ghq root)"`, summed over the files it lists.
	- Choose the lowest count that still says what the thing does, and is a word people use. Put the counts in a table in the change's design and its pull request, so the choice can be checked.
	- Generic words can still appear around the key word, as in a `tmux:` namespace; the key word carries the search.
- # Where this came from
	- [[Example]] [[2026-12-22 Tue]]: a task that types a command into a new tmux pane for me to run was named `tmux:hand-command`, and its skill `hand-codekiln-a-command`. I asked an agent to "rename [it] to dispel ambiguity throughout. 'hand' has many meanings," and, when it proposed `type-command-for-codekiln`: "think about tf idf". The counts, whole words, on that day:
		- | Word | Hits |
		  | --- | --- |
		  | `type` | 52291 |
		  | `codekiln` | 28485 |
		  | `command` | 13528 |
		  | `hand` | 4458 |
		  | `stage` | 3850 |
		  | `unsent` | 150 |
		  | `typeahead` | 8 |
		  | `prefill` | 5 |
		  | `pretype` | 0 |
	- It became `tmux:prefill` and `prefill-a-command`: "prefill" says what it does, is plain English, and its five hits are incidental. "pretype" scored 0 but isn't a word people use. [codekiln/dotfiles#1016](https://github.com/codekiln/dotfiles/pull/1016) made the rename.
