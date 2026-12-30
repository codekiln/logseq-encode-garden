logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-29 Tue]]
week:: 2026-W53

- ## Situation
	- An agent that owns a pull request merges it itself once `check-pr-ready` prints `READY`. I make only the calls that are mine, such as the open choice on [[My/Repo/GitHub/codekiln/logseq-garden]] about which commands `check-pr-ready` runs on pull requests in a repository with no CI.
- ## Complication
	- On 2026-12-29 an agent reporting on [logseq-garden#138 · record reversible prototype feature policy](https://github.com/codekiln/logseq-garden/pull/138) wrote: "PR 138 isn't merged yet. It's ready, but this garden can't print READY for any pull request until you settle a […] decision that's already waiting for you."
	- The sentence called the pull request ready when `check-pr-ready` had failed it, and made me the one holding up the agent's merge. I wrote back that evening: "it sounds like you are trying to make me responsible for merging in this repo."
- ## Question
	- How should an agent write about the next step on work it owns, when one of my calls is also open?
- ## Answer
	- The agent names itself as the one who does each next step on its own work. It mentions a call of mine only as a separate item, never as the thing holding up its own job.
	- The class of mistake is a report whose sentences make me the subject of a step that belongs to the agent. The preference [[My/Pref/Writing/Give every sentence a subject that can do its verb]] already asks writers to name who acts. It now has a section with this case as its before and after.
- ## Where it lives
	- [[My/Pref/Writing/Give every sentence a subject that can do its verb]], section "Name the agent as the one who acts on its own work": the preference every agent reads through the `write-for-codekiln` skill.
	- The pull request that adds the section and this page: [logseq-encode-garden#1080 · an agent names itself as who acts on its own work](https://github.com/codekiln/logseq-encode-garden/pull/1080)
- ## How it is checked
	- There is no mechanical check yet. Nothing can tell by itself who a sentence should name. Agents reread their report against the preference before sending it, as the `write-for-codekiln` skill asks.
