logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-18 Fri]]
week:: 2026-W51

- ## What changed
	- An agent that drafts something I will send to other people writes it in a Markdown file, opens it in the window's LazyVim with `tmux:show-page` when in tmux, and names the file in chat without pasting the draft there. It asks to post by pointing at the file, and puts the text where it will be sent once I say it's ready. Links in a draft are `[text](url)`, with garden pages pinned to a commit.
- ## Why
	- [[Person/codekiln]] at 10:10 ET: "If ever any of my agentic harnesses want to draft something for me to send to other people, I expect them to not draft it in chat. I expect them to draft it in an area where we can collaboratively edit it in Markdown. And usually, if we're in tmux, that's going to be in the associated neovim, lazyvim session."
	- The `draft-message-for-codekiln` skill put a draft straight into its destination, with a Markdown file only as a fallback, and no global rule reached an agent that drafted without loading the skill.
- ## Where it lives
	- [[My/AI/Rule/Draft-for-Others-in-a-Markdown-File]], added in [logseq-encode-garden#759 draft for others in a Markdown file](https://github.com/codekiln/logseq-encode-garden/pull/759), holds the rule and its check.
	- [dotfiles#631 draft for others in a Markdown file, not in chat](https://github.com/codekiln/dotfiles/pull/631) adds the pointer to the global root rule and rewrites the skill's "Where the draft goes" section, for [dotfiles#630](https://github.com/codekiln/dotfiles/issues/630).
	- [dotfiles#632](https://github.com/codekiln/dotfiles/pull/632) syncs and archives its OpenSpec change `drafts-in-markdown-not-chat`.
- ## How it is checked
	- There is no mechanical check yet: nothing in an agent's reply marks text as meant for someone else, so a hook can't tell a draft from an explanation.
	- A scripted `claude -p` scenario, drafting a Slack reply to a colleague, passed with the global rule's wording: the agent wrote a Markdown file and its reply named the file without the draft. The first wording failed, because the agent pasted the draft when it couldn't open the file; the rule now covers that case. Codex and Copilot CLI receive the rule but were not run.
