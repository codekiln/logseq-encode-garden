see-also:: [[My/Pref/Dev/Tool/SCM/Commit Message Style Preferences]], [[Conventional Emoji Commits]]

- A pull request title is read in a list, so it names the change in a handful of plain words, in the commit style:
	- `<emoji> <type>(<scope>): <short plain subject>` plus the issue or ticket key, as in `🐛 fix(test): 30 broken tests pass again (#902)` or `✨ feat(release): PD-12345 name the step the release stops on`.
- The subject is one change, not a sentence: no `;`, no comma clause, no colon or dash joining a second idea, no final period, and 60 characters or fewer without the key.
- When the branch names an issue or ticket, the title carries that key.
- # Why
	- I skipped [dotfiles#907 30 broken tests pass again](https://github.com/codekiln/dotfiles/pull/907) under its first title, "Turn the 22 waiting tests green; keep real mise off the configs above a test (#902)": it didn't say what the change was or why it needed me. Earlier I called a title made of two comma-joined clauses terrible.
- # How it is checked
	- `check-pr-title` in my dotfiles refuses a title that breaks this page before `gh pr create` or `gh pr edit --title`, in [[Claude Code]], [[Codex/CLI]], [[GitHub/CoPilot/CLI]] and [[CursorAI/CLI]], and links here. See [dotfiles#919 check PR titles in every harness](https://github.com/codekiln/dotfiles/pull/919).
