see-also:: [[check-pr-ready]], [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]], [[My/AI/Rule/Rules-Start-Dynamic-and-Latch-Static]]

- # How a pull request reaches codekiln
	- An agent runs [check-pr-ready](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/bin/executable_check-pr-ready) before it names a pull request to codekiln. The flowchart shows what check-pr-ready asks, in order, and where each answer sends the pull request. The words are defined under "Words on these pages" on [[check-pr-ready]].
	- ```mermaid
	  flowchart TD
	    PR[An agent's pull request] --> CI{"Did CI pass on the branch merged with main as it is today?"}
	    CI -- no --> TODO[To-do list for the agent]
	    CI -- yes --> TH{Is every discussion thread resolved?}
	    TH -- no --> TODO
	    TH -- yes --> MC{Does it merge without a conflict?}
	    MC -- no --> TODO
	    MC -- yes --> CV{Does it meet the repository's conventions?}
	    CV -- no --> TODO
	    CV -- yes --> G{"Does it delete or change a readiness rule in test/check-pr-ready.sh, or remove a repository requirement from .github/pr-ready.json?"}
	    TODO -. the agent fixes each item and runs check-pr-ready again .-> PR
	    G -- yes --> HD[Human Decision page for codekiln]
	    G -- no --> AM[Agent merge]
	    G -- "a removed setup line no entry covers" --> AU["The agent adds an entry to setup-lines.json and a test of it to test/find-readiness-edits.sh"]
	    AU -. runs check-pr-ready again .-> G
	  ```
	- Only a readiness rule in check-pr-ready's own [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh) can send a pull request to codekiln. Every other test, in this repository or any other, never comes to codekiln: an agent adds, changes or deletes it, and the agent merges the pull request once check-pr-ready prints `READY`.
	- ## What each step asks
		- **Did CI pass on the branch merged with main as it is today?** Every CI job on the pull request finished and passed, and at least one ran. In a repository without CI, the command in the repository requirement `command_when_no_ci` passed on the pull request's branch merged with main as it is today; in codekiln's dotfiles that command runs the pre-commit hooks over every file. [codekiln/dotfiles#1143 · run command_when_no_ci on the branch merged with main](https://github.com/codekiln/dotfiles/pull/1143) adds that merge with main.
		- **Is every discussion thread resolved?** No review thread is open, and the last conversation comment from a person has a reply or a commit after it.
		- **Does it merge without a conflict?** GitHub says the pull request merges cleanly, and it isn't a draft.
		- **Does it meet the repository's conventions?** The title passes `check-pr-title`, and the title, description and labels match the repository requirements in [.github/pr-ready.json](https://github.com/codekiln/dotfiles/blob/main/.github/pr-ready.json).
		- **To-do list for the agent**: each failed step is one line the agent fixes; nothing on the list reaches codekiln.
		- **Does it delete or change a readiness rule, or remove a repository requirement?** [find-readiness-edits](https://github.com/codekiln/dotfiles/blob/ghi-1154-bar-tightens-merges/chezmoi/dot_local/bin/executable_find-readiness-edits) compares [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh) and [.github/pr-ready.json](https://github.com/codekiln/dotfiles/blob/main/.github/pr-ready.json) on main where the pull request's branch was made with the same files on the branch. The answer is yes when an `expect` line is gone or different, or when a key, value or list item of `.github/pr-ready.json` is gone or different. Each yes is a readiness edit.
		- **Human Decision page for codekiln**: the agent brings the pull request on a page made per [[Logseq/Entity/Decision/Human]], and merges it only on codekiln's `merge`.
		- **Agent merge**: the agent merges the pull request itself once check-pr-ready prints `READY`; codekiln isn't asked.
		- **The agent adds an entry to setup-lines.json**: find-readiness-edits found a removed setup line that no entry in [setup-lines.json](https://github.com/codekiln/dotfiles/blob/ghi-1154-bar-tightens-merges/chezmoi/dot_local/share/check-pr-ready/setup-lines.json) covers. The agent adds an entry that says whether removing that kind of setup line is a readiness edit, and a test of the entry in [test/find-readiness-edits.sh](https://github.com/codekiln/dotfiles/blob/ghi-1154-bar-tightens-merges/test/find-readiness-edits.sh), then runs check-pr-ready again.
