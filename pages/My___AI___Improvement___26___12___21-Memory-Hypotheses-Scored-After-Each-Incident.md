logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-21 Mon]]
week:: 2026-W52

- ## What changed
	- On Omarchy, a headless agent scores the garden's memory hypotheses against each new memory capture, a few minutes after it completes, and against the day's rollup each morning. It may edit only the hypothesis pages, the day's log and the journal; it records each capture's folder name in the private computer log, and messages the main manager when a hypothesis is added or changes status. The class: a fix for an incident that nobody checks against the next incident, so a wrong guess about memory stays in force.
- ## Why
	- [dotfiles#876 Test each memory fix against the next incident on Omarchy](https://github.com/codekiln/dotfiles/issues/876): memory kills kept recurring after each fix, and no step tested the fix's hypothesis against the evidence of the next kill.
- ## Where it lives
	- [dotfiles#937 score memory hypotheses after each capture and each morning](https://github.com/codekiln/dotfiles/pull/937), for [dotfiles#875 Score the garden's memory hypotheses after each capture and each morning](https://github.com/codekiln/dotfiles/issues/875): the `memory:score-hypotheses` task, its path and timer units, and the shared ship flow it uses with `logseq:unfinished-log`.
	- [logseq-encode-garden#903 docs: publish the Omarchy memory hypothesis register](https://github.com/codekiln/logseq-encode-garden/pull/903): the `score-memory-hypotheses` skill the task runs, the [[Omarchy/Hypothesis]] register with its 17 hypothesis pages, and [[Logseq/Entity/Hypothesis]], which says how a hypothesis page is named and what it may quote.
- ## How it is checked
	- `test/memory-score.sh`, run by Lefthook, scores fixture captures in fixture gardens with a stub agent, and checks that an edit outside the allowed pages stops the run and that each capture is scored once. A real Claude Code run checked that its permission settings refuse writes outside the hypothesis pages without a prompt.
