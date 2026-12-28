logseq-entity:: [[Logseq/Entity/Concept]]
see-also:: [[GitHub/Merge-Queue]], [[GitHub/PR/Auto-Merge]]

- # [Branch protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
	- Rules a repository owner sets on a branch such as `main`: which status checks must pass before a pull request merges, whether reviews are required, and whether force pushes are allowed.
	- "Require branches to be up to date before merging" (`strict` in the API) lets a pull request merge only when it contains the newest commit of the branch it merges into. It is off by default. When the branch moves faster than CI finishes, a pull request falls behind before its checks pass, and someone has to merge the branch in and wait for CI again.
	- Read a branch's settings with `gh api repos/<owner>/<repo>/branches/<branch>/protection`.
