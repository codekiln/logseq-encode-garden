see-also:: [[MacOS/TCC]], [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]], [[My/AI/Rule/Escalate-Only-Decisions-at-My-Level]]

- When a step of yours would read another app's private data on my Mac, macOS stops me with *"claude" would like to access data from other apps*, and the prompt doesn't say which step or which app. I have to answer a privacy question with no context, in the middle of other work. Avoid that step; when you can't, warn me first.
- # Steps that reach another app's data
	- A path into `~/Library/Containers` or `~/Library/Group Containers`, such as the ChatGPT, Messages or 1Password app's folders.
	- A recursive search, listing or size count rooted at my home folder or `~/Library`, such as `find ~`, `rg pattern ~/` or `du -sh ~/Library`. It walks into those folders.
	- A run of the [[1Password/Dev/CLI]] `op`, which opens 1Password's group container to find the desktop app.
	- Listing a protected folder to check what's there raises the prompt too. Don't look.
- # What to do instead
	- Get the file another way: a download through the browser, or an export I save to `~/Downloads`.
	- Narrow a search to the project folder you need.
	- When no other way works, bring me a Decision page that names the step and the app whose data it reads, per [[My/AI/Rule/Bring-Me-a-Decision-With-Zero-Hoops]].
	- Never click or script the prompt, and never change Privacy & Security settings.
- # How it's checked
	- In my dotfiles, the `check-other-app-data` hook runs before each tool call in [[Claude Code]] and Codex and blocks the three kinds of step above with this page's link.
	- My dotfiles never run `op` during shell startup: `op`'s Tab completion loads the first time I press Tab after `op`.
- [[Example]] [[2026-12-18 Fri]]: at 15:33 the prompt appeared with no warning. A Claude Desktop scheduled task had run a harmless `cd` and `git status`, and the zsh startup in my dotfiles ran `op completion zsh` to refresh a cache. [[MacOS/TCC/Decision/Let-Claude-Code-Reach-Other-Apps-Data]]
