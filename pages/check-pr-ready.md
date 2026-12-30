logseq-entity:: [[Logseq/Entity/Software/Project]]
see-also:: [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]], [[check-pr-ready/Glossary]]

- # check-pr-ready
	- 	- I found that my agents were telling me to review [[MR]]s that were insufficiently mature; they:
		- lacked a title that meets my standards
		- had merge conflicts or CI failures
		- had unresolved PR comments,
		- etc.
	- As a result, now my dotfiles install a script into `~/.local/bin/check-pr-ready` that validates whether a pull request meets certain rules. It exits 0 only when all pass, and otherwise prints a to-do list.
	- See my [[My/Dotfiles]] repo's [openspec/specs/pr-ready-check](https://github.com/codekiln/dotfiles/blob/main/openspec/specs/pr-ready-check/spec.md) for the rule.
	- When agents want to make a [[MR]] into a repository has no [[CICD]], it 
		- runs the command the repository names under `command_when_no_ci`; in the dotfiles that command runs the [[lefthook]] pre-commit hooks over every file.
		- I choose that command in my dotfiles' [.github/pr-ready.json](https://github.com/codekiln/dotfiles/blob/main/.github/pr-ready.json).
		- When a pull request's branch was made before a fix landed on `main`, check-pr-ready used to run the command on the branch as it was, without that fix. That happened with a test that uses up memory on purpose: I fixed the test on `main`, but older branches still ran the old version, and Omarchy showed me out-of-memory warnings. So now check-pr-ready first merges the pull request's branch into a temporary copy of `main` and runs the command there. That way the command tests what `main` will hold after the real merge.
	- Any repository can add its own requirements in a .github/pr-ready.json file, such as labels every pull request must carry.
	- When the pull request meets every requirement, check-pr-ready prints `READY`, and the agent that opened the pull request merges the pull request without asking me, unless the pull request could make check-pr-ready easier to pass. When check-pr-ready prints a to-do list instead, the agent fixes each item on it.
		- An agent could make check-pr-ready easier to pass, for example by changing check-pr-ready so it stops listing unresolved comments. check-pr-ready has its own test file, [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh), and I call each test in that file a readiness rule. In each readiness rule, the test file hands check-pr-ready a pretend pull request and checks what check-pr-ready answers. For example, in one readiness rule the pretend pull request has an unresolved review comment, and the readiness rule checks that the comment lands on the to-do list. My pre-commit hooks run every readiness rule. If an agent changed check-pr-ready to stop listing unresolved comments, that readiness rule would fail. But the agent could also change or remove that readiness rule in the same pull request, and then check-pr-ready would still print `READY`.
		- So my dotfiles also install [find-readiness-edits](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/bin/executable_find-readiness-edits), a program that tells an agent whether a pull request removes or changes a readiness rule, or changes .github/pr-ready.json, where a repository lists its own requirements and the command check-pr-ready runs. When find-readiness-edits finds either, the agent brings the pull request to me on a Decision page instead of merging it. An agent makes such a change only when the change is the point of its work, never to reach me or to get past a to-do item.
		- The flowchart on [[check-pr-ready/Explanation/How-a-Pull-Request-Reaches-codekiln]] shows every step from an agent opening a pull request to the agent merging it or bringing it to me.
		- [[check-pr-ready/Glossary]] defines readiness rule, repository requirement, readiness edit and setup line, and says where each lives.
