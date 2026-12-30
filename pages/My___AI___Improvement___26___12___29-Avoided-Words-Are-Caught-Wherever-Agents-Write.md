logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-29 Tue]]
week:: 2026-W53

- ## Situation
	- My dotfiles check `mise run prose:lint` warns an agent about the words on [[My/AI/Rule/How to Communicate Effectively With Me/Words and Phrases to Avoid]] and says what to write instead. On 2026-12-28 it learned to catch every form of a word, such as `gated` and `gating`.
- ## Complication
	- On 2026-12-29 agents still wrote `gate` to me. garden-manager titled a logseq-garden Decision page `Declare-a-Local-Readiness-Gate`, and encode-manager wrote `local gate` in a reply.
	- The check ran from a hook that only the dotfiles repository loaded, and only where a `.vale.ini` exists. logseq-garden has neither, so garden-manager never saw a warning. Replies, briefs to other agents and the text agents add to scripts were never checked anywhere.
	- On 2026-12-28, in the dot-manager pane: "I don't want to 'ban' it I want agents to avoid it."
- ## Question
	- How does an agent hear about an avoided word wherever it writes one to me or to another agent, without the word becoming a ban?
- ## Answer
	- A new script, `check-words-to-avoid`, runs from the global hooks in [[Claude Code]] and [[Codex/CLI]]. It checks files written in any repository, briefs sent with `SendMessage` or to a subagent, and each reply before it reaches me, asking once. `msg:send` checks a message on its way out, and a pre-commit hook in the dotfiles checks lines added to scripts, where a name like `run_gate` counts. Each one warns and says what to write instead, and nothing refuses.
	- The class of mistake: a check that covers one surface, so the word reaches me through every surface it doesn't cover. `gate` is the example, per [[My/AI/Rule/Fix-the-Class-Not-the-Instance]].
- ## Where it lives
	- [codekiln/dotfiles#1203 Warn agents about avoided words in replies, briefs, other repositories and tool code](https://github.com/codekiln/dotfiles/pull/1203): the script, the global hooks, `msg:send`, the pre-commit hook and the OpenSpec change `avoided-words-every-surface`.
	- [codekiln/dotfiles#1199](https://github.com/codekiln/dotfiles/issues/1199), the issue that lists the surfaces.
- ## How it is checked
	- `test/check-words-to-avoid.sh` in the dotfiles feeds the script a reply, a brief, a script edit, a Codex patch, staged files and a `msg:send` message, and checks that the global hooks reach Claude Code and Codex. A pre-commit hook runs it whenever the script, the hooks or `prose:lint` change.
