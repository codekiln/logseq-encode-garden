logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-22 09:10 EST
asked-by:: `garden-is-the-system-of-record`, a worker under `encode-manager-26-12-19-sun`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-fable-5-2", search="Garden-Is-the-System-of-Record-for-Agent-Standards")`
date:: [[2026-12-19 Sat]]

- # Should the garden be the only place a rule for agents is written by hand, and where does wording for one model live?
	- ## Situation
		- You said on [[2026-12-19 Sat]]: "I would prefer for the system of record to be logseq. The reason why I would prefer the system of record for my tmux and neovim and other rules to be logseq is that I want to be expected to read it and vet it and have it be cross-linked with other things in my garden."
		- You also said: "it is more important to me that my system is efficient and compatible across harnesses", and "Part of the problem here is that different models need to be prompted differently."
		- Today a rule is written by hand in several places. [[My/AI/Agent/Fleet/Explanation/Where-the-Tmux-Standard-and-the-Learning-Loop-Live]] found the tmux standard in about twenty: garden pages, `overview.md` in [[My/Dotfiles]], which [[rulesync]] turns into `CLAUDE.md` and `AGENTS.md`, four skills, specs and tasks.
	- ## Complication
		- A garden page is written for you. A model may follow the rule only when it is worded another way, placed in another file, or cut to one sentence. That wording is tuned by running eval cases, and it changes when a model changes.
		- If that wording lives in the garden, you are expected to read and vet text written for a model. If it lives in the dotfiles, some text that steers your agents is outside the garden you read.
		- `garden-is-the-system-of-record` asks, after writing "The garden is the system of record" into [[My/AI/Continual-Learning-Policy]] at your request.
		- The policy is a design you haven't adopted, and turning part of it into a rule is yours. The choice also weighs two things you both asked for on [[2026-12-19 Sat]]: a garden you read and vet, and agents that work well on every model with less of your attention.
	- ## Question
		- Do you adopt "the garden page is the only hand-written statement of a rule" as a rule under [[My/AI/Rule]], and where is wording for one model kept?
	- ## Recommendation
		- Adopt it, and keep wording for one model in the dotfiles. Each rule page stays written for you. Harness files hold a pointer to the page, a generated copy of it, or a command. Wording for one model goes in an adapter file beside the eval results, each entry tied to the eval case that fails without it, and it is deleted when a newer model passes without it.
		- The reason: that wording is a measured setting, like a timeout. Vetting it would be the rule-judging [[Idea/Preferences-That-Earn-Interest]] calls a slog. The rule itself never leaves the garden, because an adapter that needs to say something new sends that sentence to the page first.
	- ## Options
		- ### Adopt it; wording for one model lives in the dotfiles
			- You read and vet one page per rule. Agents tune delivery by eval results without asking you. The rule page links its row in the results table, so you can see which models needed other wording.
			- Some text your agents read is outside the garden, though it is derived from a page and removed by a test.
			- Reply: `dotfiles`
		- ### Adopt it; wording for one model lives in the garden
			- Each variant is a block under the rule page, such as a child page named for the model. Everything that steers an agent is in the garden and cross-linked.
			- More pages for you to read, written for models, and each model release changes them. A dotfiles task still has to copy them into harness files.
			- Reply: `garden`
		- ### Adopt it; pointers only
			- Harness files hold links to garden pages and commands, and no rule text at all, generated or otherwise. Nothing can differ from the page.
			- Every session reads garden pages before it works. On [[2026-12-19 Sat]] the pages under [[My/AI/Rule]] are 15,551 words against 2,119 in `overview.md`. A weaker model that needs other wording has no place to get it.
			- Reply: `pointers`
		- ### Leave it as a design
			- Nothing becomes a rule. Agents keep writing rules into skills and `overview.md` when that is nearest to hand, and the audit's findings repeat.
			- Reply: `wait`
	- ## Evidence
		- The design: "The garden is the system of record" on [[My/AI/Continual-Learning-Policy]].
		- The audit: [[My/AI/Agent/Fleet/Explanation/Where-the-Tmux-Standard-and-the-Learning-Loop-Live]].
		- [codekiln/dotfiles#728 Generate overview.md's garden-rule sections from the garden pages they name](https://github.com/codekiln/dotfiles/issues/728) builds the generated copy for `overview.md`. It is open and doesn't wait on this decision.
		- `overview.md` begins with `targets: ["claudecode", "codexcli", "copilotcli"]`. That [[rulesync]] field limits a rule file to named harnesses. Nothing in the dotfiles varies a rule by model today, and the adapter file is proposed here.
		- [[Hatchery/Article/26/12/The-Bitter-Lesson-for-Agent-Memory]] found written guidance helped weaker models and did nothing measurable for the strongest, which is why wording for one model should be expected to come and go.
		- A worked example on [[2026-12-19 Sat]]: [[ChatGPT/Deep-Research/How-To/Run-a-Report-and-File-It]] holds the whole Deep Research process, and the skill `chatgpt-deep-research` only names that page and two others. It fits every option above but `wait`.
		- Related rules: [[My/AI/Rule/Store memory where every agent can read it]], [[My/AI/Rule/Suggest-Fixes-That-Reach-Every-Agent]], [[My/Principle/Own-the-System-Around-the-Models]].
	- ## My Decision
		-
