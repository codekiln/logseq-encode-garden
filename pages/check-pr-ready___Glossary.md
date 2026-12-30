see-also:: [[check-pr-ready]], [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]], [[check-pr-ready/Explanation/How-a-Pull-Request-Reaches-codekiln]]

- # check-pr-ready Glossary
	- My agents and I call the parts of my standard for a ready pull request by these names, so an agent in any repository means what I mean.
	- ## PR readiness rule
		- One rule of my standard for a ready pull request, such as "an unresolved review thread is a to-do". Short form: readiness rule.
		- Each readiness rule is one `expect` line in check-pr-ready's own test file, [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh) in my dotfiles. The line hands check-pr-ready a pretend pull request and says what check-pr-ready must answer. My dotfiles' pre-commit hooks run every readiness rule.
	- ## Repository requirement
		- One thing a repository adds to my standard for its own pull requests, such as a label every pull request must carry, or `command_when_no_ci`, the command check-pr-ready runs when no CI ran on a pull request.
		- Each repository requirement is one entry of that repository's `.github/pr-ready.json`, such as [my dotfiles' .github/pr-ready.json](https://github.com/codekiln/dotfiles/blob/main/.github/pr-ready.json). check-pr-ready reads the file from the branch the pull request merges into.
	- ## Readiness edit
		- A pull request that deletes or changes a readiness rule, or removes a repository requirement. It comes to me on a Human Decision page, per [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]]. My agents merge every other pull request once check-pr-ready prints `READY`.
		- [find-readiness-edits](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/bin/executable_find-readiness-edits) in my dotfiles finds readiness edits, and check-pr-ready runs it.
	- ## Setup line
		- A line of [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh) outside every readiness rule, such as one that writes a file a readiness rule reads.
		- Removing a setup line can change what a readiness rule requires, so find-readiness-edits looks each removed setup line up in [setup-lines.json](https://github.com/codekiln/dotfiles/blob/main/chezmoi/dot_local/share/check-pr-ready/setup-lines.json). When no entry covers it, the pull request goes back to the agent that opened it, which adds an entry.
