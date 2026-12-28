see-also:: [[check-pr-ready]], [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]], [[My/AI/Rule/Rules-Start-Dynamic-and-Latch-Static]]

- # How a pull request reaches codekiln
	- An agent runs [[check-pr-ready]] before it names a pull request to codekiln. The chart shows what the check asks, in order, and where each answer sends the pull request.
	- ```mermaid
	  flowchart TD
	    PR[An agent's pull request] --> CI{CI green on the head merged into main's tip?}
	    CI -- no --> TODO[To-do list for the agent]
	    CI -- yes --> TH{Every discussion thread resolved?}
	    TH -- no --> TODO
	    TH -- yes --> MC{No merge conflict?}
	    MC -- no --> TODO
	    MC -- yes --> CV{Conventions met?}
	    CV -- no --> TODO
	    CV -- yes --> G{Deletes or changes a test case, or removes a requirement?}
	    TODO -. the agent fixes it and runs the check again .-> PR
	    G -- yes --> HD[Human Decision page for codekiln]
	    G -- no --> RV[Ordinary review]
	    RV --> M[Merge]
	    G -- "can't tell" --> AU[The agent adds a rule and a test that decide it, in the same pull request]
	    AU -. runs the check again .-> G
	  ```
	- ## What each box checks
		- **CI green on the head merged into main's tip**: every CI check on the pull request finished and passed, and at least one ran. In a repository without CI, the command its `.github/pr-ready.json` names under `command_when_no_ci` passed on the pull request merged into the base branch as it stands now; in the dotfiles that command runs the pre-commit hooks over every file. [codekiln/dotfiles#1143 · check the head merged into its base's tip](https://github.com/codekiln/dotfiles/pull/1143) brings the merge into main's tip.
		- **Every discussion thread resolved**: no review thread is open, and the last conversation comment from a person has a reply or a push after it.
		- **No merge conflict**: GitHub says the pull request merges cleanly, and it isn't a draft.
		- **Conventions met**: the title passes `check-pr-title`, and the title, description and labels match what the base branch's `.github/pr-ready.json` asks for.
		- **To-do list for the agent**: each failed check is one line the agent fixes; nothing on the list reaches codekiln.
		- **Deletes or changes a test case, or removes a requirement**: `check-pr-bar` compares `test/check-pr-ready.sh` and `.github/pr-ready.json` where the pull request branched with its head. It answers yes when an `expect` test case is gone or different, or when a key, value or list item of `.github/pr-ready.json` is gone or different.
		- **Human Decision page for codekiln**: the agent brings the pull request on a page made per [[Logseq/Entity/Decision/Human]], and merges it only on codekiln's go.
		- **Ordinary review**: the pull request merges in the repository's usual flow; in codekiln's dotfiles and gardens the agent merges it itself.
		- **The agent adds a rule and a test that decide it**: `check-pr-bar` found a line removed from `test/check-pr-ready.sh` outside any test case that no rule in `bar-rules.json` places. The agent adds a rule that says whether that kind of line needs codekiln, and a case in `test/check-pr-bar.sh`, then runs the check again.
