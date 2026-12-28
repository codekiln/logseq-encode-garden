logseq-entity:: [[Logseq/Entity/Concept]]

- # [Auto-merge for pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/automatically-merging-a-pull-request)
	- GitHub merges a pull request on its own once every required review and required status check passes, with the merge method chosen when auto-merge was turned on, such as squash.
	- `gh pr merge <number> --auto --squash` turns it on from a terminal; the pull request page has an "Enable auto-merge" button. Turning it off again: `gh pr merge <number> --disable-auto`.
	- When branch protection requires branches to be up to date, auto-merge still waits for that; with GitHub's merge queue, or after someone updates the branch, it merges once the checks pass on the current head.
