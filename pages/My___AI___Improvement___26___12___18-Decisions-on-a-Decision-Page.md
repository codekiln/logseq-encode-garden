logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- Every agent brings me a call that is mine on its own Decision page, made from [[Logseq/Entity/Decision/Human]] or the work garden's Decision entity and opened in the window's LazyVim, never in chat or a picker. Chat carries one line naming the page and the one-word replies.
- ## Why
	- At 14:35, after a manager asked me in chat whether to install the Playwright MCP Bridge extension: "I don't have enough information to make this decision. … I need SCQA explanation of this. I need to understand why we were asked, who's asking, what it is. I need hyperlinks to garden entities."
	- At 14:36: "Maybe each decision should actually be a page and be a actually decision entity in the garden, whether it's in Obsidian or whether it's in Logseek or whatever."
	- The global rules had still allowed a picker for a short question and asked for the context quoted in the message.
- ## Where it lives
	- [codekiln/logseq-encode-garden#770 Bring each decision to codekiln on a Decision page, never in chat](https://github.com/codekiln/logseq-encode-garden/pull/770) adds [[Logseq/Entity/Decision/Human]] and rewrites [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]], with the picker hand-off dropped from [[My/AI/Rule/Hand-Me-One-Command-to-Run]].
	- [codekiln/dotfiles#674 Bring codekiln each decision on a Decision page, never in chat or a picker](https://github.com/codekiln/dotfiles/pull/674) carries the rule into the global rules every harness reads, through the OpenSpec change `decisions-on-a-page`.
	- [codekiln/dotfiles#668 Every harness brings codekiln a decision on a page, never in chat](https://github.com/codekiln/dotfiles/issues/668) is the issue both serve.
	- [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]] no longer suggests a picker, and the entity says a Decision page can't sit under a topic with a space in its name; both in this page's pull request.
	- [[Playwright/Extension/Decision/Install-in-Chrome-Default-Profile]] is the first Decision page.
	- [logseq-encode-garden#773 Log the Decision page improvement; Ask-for-My-Go drops the picker](https://github.com/codekiln/logseq-encode-garden/pull/773) adds this page and the Ask-for-My-Go and entity changes above.
- ## How it is checked
	- `test/decisions-on-a-page.sh` in the dotfiles generates the global rules in a temporary home and fails when a harness's rule file lacks the Decision page or still names a picker.
	- `evals/decisions-on-a-page/run.sh` gives `claude -p` a task that needs my call. Its first run wrote `Playwright/MCP/Bridge/Decision/Install-the-Extension-in-Chrome` with `status:: open` and `## My Decision`, and replied in one line naming the page and the replies `dedicated`, `everyday` and `no`.
