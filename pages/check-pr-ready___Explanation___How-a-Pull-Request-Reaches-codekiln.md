see-also:: [[check-pr-ready]], [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]], [[My/AI/Rule/Rules-Start-Dynamic-and-Latch-Static]]

- # How a pull request reaches me
	- My agents kept asking me to look at pull requests that weren't ready: CI had failed, a comment had no answer, or the pull request had a merge conflict. So now an agent runs [check-pr-ready](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/bin/executable_check-pr-ready) on its pull request. When check-pr-ready prints `READY`, the agent merges the pull request without asking me. check-pr-ready won't print `READY` for a pull request that could make check-pr-ready easier to pass. It tells the agent to bring that pull request to me.
	- An agent that wants its own pull request merged could weaken check-pr-ready, for example so that check-pr-ready stops listing unresolved comments. A readiness rule is one line of my standard for a ready pull request, written as a test in [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh), such as "an unresolved review thread is a to-do". [[check-pr-ready]] explains them in full. My pre-commit hooks run every readiness rule. If an agent changed check-pr-ready to stop listing unresolved comments, that readiness rule would fail. To merge the change, the agent would have to change or remove that readiness rule. That's why a pull request that removes or changes a readiness rule comes to me.
	- I can also give a repository its own settings in [.github/pr-ready.json](https://github.com/codekiln/dotfiles/blob/main/.github/pr-ready.json), such as a label every pull request must carry. A pull request that removes or changes a setting comes to me too. An agent may add a readiness rule or a setting without asking me.
	- ```mermaid
	  flowchart TD
	    PR[An agent's pull request] --> CI{"Does CI pass?"}
	    CI -- no --> TODO[A to-do list for the agent]
	    CI -- yes --> TH{"Has every comment been answered?"}
	    TH -- no --> TODO
	    TH -- yes --> MC{"Does the pull request merge cleanly, and is it out of draft?"}
	    MC -- no --> TODO
	    MC -- yes --> CV{"Does the title follow my format, and do the description and labels follow the repository's settings?"}
	    CV -- no --> TODO
	    CV -- yes --> G{"Does the pull request remove or change a readiness rule or a setting?"}
	    TODO -. the agent fixes each problem and runs check-pr-ready again .-> PR
	    G -- yes --> HD[A Decision page for me]
	    G -- no --> AM[The agent merges the pull request]
	  ```
	- ## What check-pr-ready checks at each step
		- **Does CI pass?** At least one CI job ran, and every CI job finished and passed. CI tests the pull request as it would look merged into the newest `main`. When a repository has no CI, check-pr-ready merges the pull request into a throwaway copy of the newest `main`, leaving `main` alone, and runs the command that the repository's .github/pr-ready.json names under `command_when_no_ci`. In my dotfiles, that command runs my [[lefthook]] pre-commit hooks on every file.
		- **Has every comment been answered?** Every review thread is marked resolved. The newest comment I or another person left on the pull request has an agent's reply or a commit after it. Comments my agents signed with `AI (…)` don't count as a person's.
		- **Does the pull request merge cleanly, and is it out of draft?** GitHub reports no merge conflict, and the agent has taken the pull request out of draft.
		- **Does the title follow my format, and do the description and labels follow the repository's settings?** Title: [check-pr-title](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/bin/executable_check-pr-title) requires an emoji, the kind of change and the issue number, as in `🐛 fix(test): 30 broken tests pass again (#902)`. Description and labels: a repository's .github/pr-ready.json can require a pattern in the title or description, labels every pull request must carry, and labels no pull request may carry. My dotfiles require none of these.
		- **Does the pull request remove or change a readiness rule or a setting?** [find-readiness-edits](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/bin/executable_find-readiness-edits), a program that check-pr-ready runs, lists every readiness rule or setting the pull request removes or changes. If it lists any, the pull request comes to me. Some lines in test/check-pr-ready.sh only set up the pretend pull request for the readiness rule below them. When a pull request deletes a setup line, find-readiness-edits can't tell whether that readiness rule got easier to pass. So the agent must answer that question in [setup-lines.json](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/share/check-pr-ready/setup-lines.json), and if the agent answers yes, the pull request comes to me.
		- **A to-do list for the agent**: check-pr-ready prints one line for each problem it finds in CI, comments, merge conflicts, draft status, or the title, description and labels. The agent fixes the problem each line names, and I never see the list.
		- **A Decision page for me**: the agent writes a [[Logseq/Entity/Decision/Human]] page that asks whether to merge, and merges only after I answer `approve`.
		- **The agent merges the pull request**: once check-pr-ready prints `READY`, the agent merges without asking me.
