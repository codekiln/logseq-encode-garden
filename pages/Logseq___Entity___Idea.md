logseq-entity:: [[Logseq/Entity/Definition]]
see-also:: [[Idea]], [[Logseq/Pref/Page/Name]]

- # Idea
	- An **Idea** page holds something I might build, change or try, written down before anything is built. It is filed under the subject it is about, so someone reading that subject finds it.
	- ## Naming
		- `<Subject>/Idea/<Name>`, or `<Subject>/Idea/<YY>/<MM>/<Name>` with the year and month it was filed, as in [[Rust/Idea/26/12/My-Own-Cross-Platform-Key-Remapper]] and [[tmux/Idea/Pomodoro with status line and silent flash]]. Name the page per [[Logseq/Pref/Page/Name]].
		- `<Subject>` is what the idea is about: the tool it changes, the platform it runs on, or the problem it solves. An idea for one of my repositories goes under that repository's page, as in [[Person/codekiln/GitHub/logseq-gardener/Idea/Garden-Hosts-Static-Sites]].
		- Take the subject from the idea itself. The namespace of a page you were working on, of a related idea or of the most recent idea in the journal is not the subject. Ask: would someone browsing `<Subject>` expect to find this idea there?
		- An idea with no subject page yet goes under the plainest existing namespace for its topic, as in `MacOS/Idea/...` beside `MacOS/How To/...`. Top-level `Idea/<Name>` is for an idea with no subject, such as a name kept for a project not yet chosen.
	- ## Frontmatter
		- `date-created::` with the day it was filed.
		- A link to `[[<Subject>]]` or a page under it, other than sibling ideas, in `see-also::` or the body.
	- ## Journal
		- File the page in the day's journal under `[[Filed]]`, below a heading named for its subject.
	- ## Why
		- [[2026-12-28 Mon]]: two ideas, one about a site's secrets and one about a macOS menu-bar app, were filed under `AI/Coding/Idea/26/12/` beside the month's other ideas, because that was the busiest idea namespace that month. I said: "I don't see what these have to do with AI coding. One is about secrets management, and the other is a project I want to create." They were renamed to [[Secret/Management/Idea/26/12/Declare-a-Sites-Secrets-Once-and-Carry-Them-to-Any-Host]] and [[MacOS/Idea/26/12/Insomnia]].
		- [[2027-01-01 Fri]]: a pre-commit hook that failed a new idea page with no link to its subject was removed. I said: "remove the rule, because it doesn't address the problem directly, which is that some things were miscategorized." An agent that misfiles an idea links the wrong subject too, so the hook never caught a misfiled idea; it only failed ideas filed in the right place, such as `Knowledge/Garden/Idea/Agentic-Knowledge-Garden-Messenger`. I also said: "linking to the parent namespace is just a way to introduce noise into the backlinks of the namespace," and the rule "goes against my DRY principle and simplicity principle." A page's name already states its parent, so a link to that parent repeats it, per [[My/Principle/Simplify/Don't Repeat Yourself DRY]] and [[My/Principle/Simplify]]. See [[My/AI/Improvement/27/01/01-No-Hook-Checks-That-an-Idea-Links-Its-Subject]].
