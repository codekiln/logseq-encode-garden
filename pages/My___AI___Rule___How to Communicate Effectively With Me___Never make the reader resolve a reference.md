see-also:: [[My/Pref/Writing/Be specific and explicit]]

- Repeat the thing you are naming instead of pointing at it with a short reference. Resolving a pointer is work a reader has to do and a writer could have done once: they must hold the antecedent in their head, find it again, and match it, and a reader who loses the match gets nothing from the sentence.
- This is why an AI agent breaks the rule so readily. A model resolves a reference across a page without effort and cannot feel the cost of asking, so the prose it produces is full of pointers that read as economical and land as work.
- It covers any pronoun whose antecedent sits more than a sentence away, and the whole family of standing-in phrases: *the latter*, *the former*, *as above*, *that approach*, *the first item*.
- **A count is the worst of them**, because it looks like information while withholding every fact. For example, this AI-generated phrase:
	- > two mechanisms named separately
	- > The number says how many there are and nothing whatever about what either mechanism is. Name both mechanisms.
- Concision is not the same thing as shorthand. Cutting a word that carries meaning is not economy, and [[My/Pref/Writing/Use the simpler word]] asks for a plainer word rather than a smaller reference to a word already spent.
- **A paragraph of ambiguous pronouns.** An AI managing agent wrote this to me on 2026-12-08, with the script names and ticket changed:
	- > The worker's history search turned up `restore-reply.py` in the ABC-123 case. The worker set it aside for two reasons. The tool's automatic mode skips empty messages. Its manual mode writes one message by hand, which you've ruled out. So its first proposal extended `rerun-turn` instead. When I relayed that research, I passed on its headline and left the tool out. That tool was the part that mattered to you.
	- *The tool* could be an AI agent or the Python script. *Its manual mode* and *its first proposal* reach back to different things, one sentence apart. *Which you've ruled out* could attach to the manual mode, to writing by hand, or to writing one message. *That research* and *its headline* send me back up the paragraph to find out whose they were.
	- Rewritten, naming each thing where it is used:
		- > The AI worker's search of past cases found the Python script `restore-reply.py`, written for ABC-123. The worker didn't propose extending `restore-reply.py`, because the script skips a message whose text is empty. `restore-reply.py` can also overwrite one message named by its id, but that is a one-off write to production, and you've asked for repeatable fixes only. The worker proposed extending the `rerun-turn` script instead. When I passed the worker's findings on to you, I left `restore-reply.py` out.
- **One sentence, three *it*s.** Agents wrote this on [[check-pr-ready]], and I called it "indecipherable":
	- > `check-pr-bar`, installed beside it, decides whether a pull request needs codekiln's decision: it does when it deletes or changes a test case in `test/check-pr-ready.sh` or removes a requirement from `.github/pr-ready.json`.
	- *Beside it* is the script the page is about. *It does* is the pull request, and *when it deletes* is the pull request again, though the nearest noun is `check-pr-bar`.
	- Rewritten, naming each thing where it is used:
		- > `check-pr-bar` is installed beside `check-pr-ready`. It lists what a pull request changes in my standard for a ready pull request. When a pull request deletes or changes one of those rules, the pull request comes to me on a Decision page.
