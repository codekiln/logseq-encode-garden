author:: [[Anthropic/Model/Claude/5/5/Opus]]
date-created:: [[2026-12-10 Thu]]
see-also:: [[Programming/Code Review]], [[AI/ES/26/11 Code/YouTube/Rethinking Claude Code Best Practices]], [[Person/Lydia Hallie]], [[Person/Matt Pocock]], [[Person/Steve Yegge]], [[Railway]], [[Latent Space/Pod]]

- # PR risk scoring and on-call agents: talks, posts and podcasts from 2026
	- Agents now open more pull requests than people can read, and teams are answering in two ways. Some score each PR's risk and spend human review only where the score is high. Others let an agent take the first page when an alert fires, so it gathers context or proposes a fix before a person looks. Both change what a CI/CD pipeline checks and who gets interrupted. The talks, posts and podcast episodes below, from May to November 2026, describe how particular teams do this. Each section lists the newest first.
	- ## Scoring PR risk and deciding how much human review a PR gets
		- [Rethinking Claude Code Best Practices](https://www.youtube.com/watch?v=vlfCjWuv4es), Lydia Hallie of Anthropic, AI Engineer Code Summit, 2026-11-11 (video, 17 minutes)
			- At Anthropic, how much a person reviews a PR depends on its risk. Small changes such as docs or copy need no person once the automated checks are green, ordinary product changes need one reviewer, and risky changes might need two.
			- My notes, with timestamps: [[AI/ES/26/11 Code/YouTube/Rethinking Claude Code Best Practices]].
		- [60% of Our Data PRs Now Merge With No Human Review](https://www.youtube.com/watch?v=MQiojLnK-E0), Chetas Joshi of Robinhood, 2026-11-09 (video)
			- Two layers review each data pipeline PR. Deterministic scripts check a source of truth, such as the schema registry, the lineage tool's list of downstream jobs, and whether the job will still meet its freshness SLA, and a failure turns CI red. Then an agent reviews what the scripts can't check, scores the risk, and either approves or escalates to a person with its reasoning attached.
			- In the worked example, the scripts passed, the agent found an unregistered downstream job that would break, scored the risk high and escalated. A person confirmed the job was live, and the downstream table was changed before the PR merged.
		- [Claude Mods: Flipping the Harness Inside Out](https://latent.space/p/claude-mods), Latent Space, 2026-10-21 (post)
			- The post compares Claude Mods with Cursor's PR Routing & Approval, which assigns reviewers from code ownership and commit history and can auto-approve low-risk PRs. It weighs a risk score against a threshold the team sets, findings from Cursor's Bugbot and Security reviewers, and policy files in the repo.
			- When a PR edits an approval policy, the agent reads the policy from the base branch, so a PR can't relax the rules for its own review. Cursor's docs say the feature "does not replace a full code review."
		- [The Death of the Code Review: What the Data Actually Says](https://www.youtube.com/watch?v=_mi3alkqy4s), Laurie Voss of Arize AI, AI Engineer, 2026-09-30 (video)
			- Writing code got cheap, but knowing whether to trust it did not, so review is now the bottleneck. Reviewers' effectiveness falls off past about 450 lines an hour, which puts a 10,000-line agent PR at three or four working days of real review.
			- Human review is surviving where correctness isn't cheap to check, where the blast radius is large, in security-conscious environments, and wherever someone has to put their name on the result.
		- [Fixing the PR Bottleneck](https://www.youtube.com/watch?v=LlgiOCmFG_w), [[Person/Matt Pocock]] of AIHero, AI Engineer, 2026-09-25 (video)
			- Review comes in three layers: automated checks, automated review by an agent, and human review. The first two make the human layer faster.
			- His PR skill writes a summary for the human reviewer that flags one-way doors, such as expensive migrations or data loss, and the PR's radius: what can go wrong, and how bad it is if it does.
		- [L8 Principal's Agentic Engineering Workflow](https://www.youtube.com/watch?v=iQyg-KypKAA), Kun Chen, 2026-06-20 (video)
			- Each PR his agents open carries a risk assessment, and he uses it to decide how long to spend on the diff. He doesn't read the diff of a low-risk change, because the pipeline has caught those problems time and again, and saves his review time for riskier changes.
	- ## Agents that take the first page: AI SRE and on-call
		- [Inside-Out AI: Rebuilding Airbnb Behind the Scenes and Across the Guest Experience](https://latent.space/p/airbnb), Latent Space, with Airbnb CTO Ahmad Al-Dahle, 2026-10-02 (post)
			- Airbnb teams are automating their on-call. When a Grafana limit or another monitor trips, agents spin up to triage and run the initial on-call. A person reviews any PR the agent proposes, and the agent may close the incident itself if it decides the alert was flaky.
		- [The Shape of Things to Come, Part 1: The Continuous Thunderdome](https://yegge.ai/essays/the-shape-of-things-to-come/), [[Person/Steve Yegge]], 2026-08-03 (essay)
			- For production of his game, Yegge runs named agents with fixed jobs, among them an SRE agent and a monitor for red deploys, and a war-room dashboard that shows incidents on a banner.
		- [The Age of Async Agents](https://latent.space/p/cognition), Latent Space podcast with Walden Yan of Cognition and Cole Murray of OpenInspect, 2026-05-28 (podcast)
			- Cole Murray calls SRE the most common use case he sees: wherever alerts land, in Slack or Datadog, the agent is the first responder. It may not resolve the issue, but it collects the context before a person arrives.
			- Walden Yan says Cognition calls this auto-triage internally: every alert or bug report that comes in gets Devin triaging it before anything else.
		- [Railway: The Agent-Native Cloud](https://latent.space/p/railway), Latent Space podcast with Jake Cooper of [[Railway]], 2026-05-20 (podcast)
			- Cooper went from skeptic to believer in AI SRE, but only with safe primitives. Let loose on production without a safe way to copy volumes, he says, it will eventually destroy a production database.
			- His answer is forked environments: the agent gets a read-only copy of production, with personal data transformed, and tests its change there. Most fixes an observability tool suggests are fine, but rubber-stamping the long tail of complex ones creates incidents.
