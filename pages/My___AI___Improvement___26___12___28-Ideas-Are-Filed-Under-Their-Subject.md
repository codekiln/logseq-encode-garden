logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-28 Mon]]
week:: 2026-W53

- ## Situation
	- An idea page in this garden holds something I might build or try. Most are named `<Subject>/Idea/...`, where the subject is what the idea is about, as in [[Rust/Idea/26/12/My-Own-Cross-Platform-Key-Remapper]]. Nothing written down said so: there was no [[Logseq/Entity/Idea]] page for agents to read.
- ## Complication
	- On [[2026-12-28 Mon]], agents filed an idea about a site's secrets and an idea for a macOS menu-bar app under `AI/Coding/Idea/26/12/`, the busiest idea namespace that month. The secrets page was modelled on a sibling idea it links. Reading today's journal, I said: "I don't see what these have to do with AI coding. One is about secrets management, and the other is a project I want to create."
- ## Question
	- How does an agent file a new idea under the subject it is about, not under the namespace of a page near it?
- ## Answer
	- An agent names an idea `<Subject>/Idea/...` with the subject taken from the idea, per [[Logseq/Entity/Idea]], and names every new page for its own subject, per [[Logseq/Pref/Page/Name]]. A pre-commit hook fails a new idea page that links nothing under its subject, so a namespace copied from a neighbour shows up before the commit.
	- The class of mistake: a new page takes its namespace from a page near it rather than from its own subject. The two pages were renamed to [[Secret/Management/Idea/26/12/Declare-a-Sites-Secrets-Once-and-Carry-Them-to-Any-Host]] and [[MacOS/Idea/26/12/Insomnia]].
- ## Where it lives
	- [codekiln/logseq-encode-garden#1045 File the secrets and Insomnia ideas under their subjects, and check new ideas](https://github.com/codekiln/logseq-encode-garden/pull/1045): the renames, the entity page, the naming line and the hook.
	- [[Logseq/Entity/Idea]]: how an idea is named and where its subject comes from.
	- `mise-tasks/logseq/check-idea-subject`, run as `logseq-idea-subject` in `lefthook.yml`: the check.
- ## How it is checked
	- The `logseq-idea-subject` hook runs on every commit that adds an idea page. `tests/test_check_idea_subject.py` fails today's misfiled page and passes the renamed one, an idea's child page and an edit to an existing idea.
	- [[2027-01-01 Fri]]: the hook and its test were removed, because they failed correctly filed ideas and missed misfiled ones. See [[My/AI/Improvement/27/01/01-No-Hook-Checks-That-an-Idea-Links-Its-Subject]].
