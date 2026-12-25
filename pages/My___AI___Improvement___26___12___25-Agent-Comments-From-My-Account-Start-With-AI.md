logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-25 Fri]]
week:: 2026-W52

- ## What changed
	- An agent that posts a pull request or issue comment from codekiln's GitHub account starts it with `AI (<who>): `, such as `AI (claude-code): `. `check-pr-ready` treats a comment with that prefix as an agent's, skips it, and counts it as an answer to the human comments before it. The class: a tool that reads only the author login takes an agent's words, posted under codekiln's account, for codekiln's own.
- ## Why
	- [codekiln/dotfiles#1048 check-pr-ready counts an agent's comment posted from codekiln's account as codekiln's own](https://github.com/codekiln/dotfiles/issues/1048) reported that `check-pr-ready` said NOT READY on a pull request that was ready, because the `codekiln-review` writer's reply, signed `AI (codekiln-review)` but posted from codekiln's login, counted as an unanswered comment from codekiln. The issue asked for a general signature convention, not a special case for one skill's label.
- ## Where it lives
	- [codekiln/dotfiles#1049 fix(pr-ready): an agent-signed comment is not codekiln's](https://github.com/codekiln/dotfiles/pull/1049) teaches `check-pr-ready` the `AI (` prefix, adds the rule to the global agent rules, and syncs the `pr-ready-check` spec; it is the change this page logs.
- ## How it is checked
	- `test/check-pr-ready.sh` in the dotfiles feeds `check-pr-ready` a stub GitHub with a codekiln comment and an agent-signed comment from the same login. Nothing checks mechanically that an agent adds the prefix when it posts; the global rule tells it to.
