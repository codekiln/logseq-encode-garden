logseq-entity:: [[Logseq/Entity/Concept]]
see-also:: [[GitHub/Branch-Protection]], [[GitHub/PR/Auto-Merge]]

- # [Merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue)
	- GitHub tests each queued pull request on top of the branch and the pull requests ahead of it, then merges it, so no one merges the branch into a pull request by hand. CI runs on the `merge_group` event for each group.
	- GitHub offers merge queues only for repositories that an organization owns. A repository a personal account owns, such as [[Person/codekiln/GitHub/logseq-gardener]], can't turn one on.
