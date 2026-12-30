logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-29 Tue]]
week:: 2026-W53

- ## Situation
	- My dotfiles install [[check-pr-ready]], which an agent runs before it names a pull request to me. On 2026-12-28, in [codekiln/dotfiles#1156 · only a readiness edit goes to codekiln](https://github.com/codekiln/dotfiles/pull/1156), I settled three names: a readiness rule is one `expect` line in check-pr-ready's test file, a repository requirement is one entry of a repository's `.github/pr-ready.json`, and a readiness edit is a pull request that deletes or changes a readiness rule or removes a repository requirement.
- ## Complication
	- The three names were defined only in that change's archived OpenSpec design. An agent that never worked on that change never read them.
	- On 2026-12-29 the garden manager wrote a Decision page in its own words for these ideas. I said: "check, gate, test etc are too vague. I think we used PR readiness rule to dispel ambiguity. Why isn't that being used? We worked a lot on the glossary for this the other day."
- ## Question
	- How does every agent, in every repository and harness, meet the names I settled for a tool's ideas?
- ## Answer
	- [[check-pr-ready/Glossary]] says what each name means and where it lives. check-pr-ready's help defines the three names and links the glossary, and every to-do list check-pr-ready prints links it, so an agent meets the names at the moment it deals with a pull request's readiness. The global agent rule, the skills that bring me decisions and commands, [[My/AI/Rule/Bring-Me-Only-What-I-Can-Act-On]] and [[check-pr-ready]] link it too.
	- The class of mistake is a name I settle for a tool's idea living only in the change that settled it. The fix puts the definitions in the garden and links them from the tool's own output, where any agent that uses the tool reads them.
- ## Where it lives
	- [codekiln/dotfiles#1205 · its help links the PR readiness glossary](https://github.com/codekiln/dotfiles/pull/1205): check-pr-ready's help and to-do list, the global agent rule and two skills.
	- [[check-pr-ready/Glossary]]: the definitions, added in the garden pull request that carries this page.
- ## How it is checked
	- Two readiness rules in [test/check-pr-ready.sh](https://github.com/codekiln/dotfiles/blob/main/test/check-pr-ready.sh) fail when check-pr-ready's help stops defining the three names or stops linking the glossary, or when a to-do list stops linking it. No mechanical check catches an agent that reads the names and still writes its own.
