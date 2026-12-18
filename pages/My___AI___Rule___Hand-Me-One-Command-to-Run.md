see-also:: [[My/Pref/Context-Hoop-Jumping]], [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]], [[My/AI/Rule/Tell me before you ask 1Password for a secret]], [[Claude/Code/Settings]], [[jq]], [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]]

- When you need me to act on a command, cost it in hoops: every keystroke, click and touch I spend from the moment I read your message to the moment the command has run. Pick the hand-off with the fewest.
- # Fewest hoops first
	- 1. **My Touch ID or a permission prompt is the yes.** When nothing but my approval is needed, say what the command does, then run it in the foreground. The Touch ID or the harness's permission prompt arrives right under your message, and answering it is my yes. Cost: one touch or one key.
	- 2. **One key where I'm reading.** When the call is mine to make and fits in a short question that needs no links, with options that fit on one line each, ask in the pane I'm already reading, with the recommended answer first so Enter takes it: `AskUserQuestion` in [[Claude Code]], `request_user_input` in [[Codex/CLI]], `ask_user` in [[GitHub/CoPilot/CLI]], `askQuestion` in [[CursorAI/CLI]]. Where a harness has no picker, ask for a one-word reply. Then you run the command; my yes is the go. Cost: one key, or a word and Enter.
		- Only the agent that runs the command asks, and only after checking the question is still open, per [[My/AI/Rule/Ask-for-My-Go-Where-the-Action-Runs]].
	- 3. **A page beside you, for a call that needs links.** When the call needs links, evidence or more than a few sentences, put it on a page, never in a picker. A picker shows a link as text I can't open. Then ask me for a one-word reply in chat. Cost: a `gx` for each link I want, and a word and Enter. How the page looks is under A decision on a page, below.
	- 4. **A pane with the command already typed.** When I must run it myself, because it needs my own terminal, a password prompt, or a setting an agent may not loosen, run `mise run tmux:hand-command` from my dotfiles. It opens a pane beside yours in the right folder, prints what the command does, and types the whole command without pressing Enter. Tell me where the pane is. Cost: a click on the pane and Enter.
	- 5. **Never a command I copy out of a paragraph.** Copying from a tmux pane costs about thirty keys: copy mode, select, yank, find a shell, change to the right folder, paste, and repair the line the pane wrapped. A fenced block costs nearly as much.
- # A decision on a page
	- The page has the question, why the call is mine, what happens in order, the options with your recommendation first, and the evidence.
	- Each link is a Markdown link that `gx` opens in LazyVim. Each garden page is a wikilink.
	- In tmux, run `mise run tmux:show-page <file>` from my dotfiles. It opens the page in the LazyVim pane beside yours, and starts that pane when it's missing. Then say one line in chat: the page is open to the right, and the one-word replies, recommended first.
	- Outside tmux, give me a link to the page, with the one-word replies.
	- [[Example]] [[2026-12-16 Wed]]: a manager asked me a production go/no-go in `AskUserQuestion`, with links to a ticket, a release and two pull requests in the question text. I wrote:
		- > I'm sorry but this is unreadable and not usable. I can't open those links. the PRs you're asking me to merge aren't even openeable. the question interface here doesn't help. Use nvim in tmux pane to the right and open it up with the same question where I can open the links.
		- > that question interface is almost useless for these kinds of things
		- The manager then wrote the question on a page, opened it in the LazyVim pane beside it, and asked for one word: `after`, `now` or `hold`. Every link opened with `gx`.
- # Every hand-off carries its context
	- In the same message, right before the prompt or the question: what the command does, what it reads or changes, and what it costs me, such as one Touch ID.
	- A permission dialog that arrives with no line before it costs me the scroll back to work out what it's for, or a yes I give blind. [[Example]] [[2026-12-16 Wed]]: a `gh release create` prompt arrived bare, for a repo where publishing a release deploys nothing.
	- A question I have to follow a reference to read, such as "see q1 in the proposal", costs me a browser, a diff, a file and a heading before I see it. Quote the question in the message.
- # What I counted
	- | Hand-off | Hoops from reading to done |
	  | --- | --- |
	  | Agent runs it; my Touch ID or permission prompt is the yes | 1 touch or 1 key |
	  | A picker with the recommended answer first, for a short question with no links | 1 key, plus a touch if the command asks for one |
	  | A decision page open beside you, then a one-word reply | a `gx` per link, then 3 keys |
	  | A decision with links in a picker or chat | each link copied out by hand, about 10 keys apiece |
	  | A one-word reply such as `go` | 3 keys |
	  | A pane with the command typed, folder included | 2 to 3: a click or `ctrl-b o`, then Enter |
	  | A fenced block in chat | about 25: copy mode, select, yank, a shell, `cd`, paste, Enter |
	  | A command inside a paragraph that the pane wrapped | about 30, and the folder to guess |
	  | A reference to follow before I can read the question | 10 or more before I can start deciding |
	- [[Example]] [[2026-12-16 Wed]]: a worker printed a login command that reads a credential from [[1Password]] inside a paragraph. The pane wrapped it across two lines, it ran only from one worktree, and the worker asked for a "go" sent to it or to its manager. I had to work out where to type, what to type and which folder to be in. Hand-off 1 costs one Touch ID: say which item the command reads and why, then run it.
- # A change to a file that's mine to make
	- An agent may not loosen its own settings, such as a permission or auto mode rule in `~/.claude/settings.json`. Make the change one command, and hand it over as hand-off 3.
	- The command:
		- edits the file in place
		- leaves the file as it is when the change is already there, so running it twice adds no duplicate
		- prints a check that shows the result
	- [[Example]] adding an `autoMode.allow` rule:
	  ~~~sh
	  f=~/.claude/settings.json; r='<rule text>'; jq --arg r "$r" 'if (.autoMode.allow | index($r)) then . else .autoMode.allow += [$r] end' "$f" > "$f.tmp" && mv "$f.tmp" "$f" && jq '.autoMode.allow | length' "$f"
	  ~~~
