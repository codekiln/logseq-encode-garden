logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Snowflake]]
see-also:: [[Data/Semantic View]], [[Agent/Skills]]

- # [Snowflake Cortex Agents](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents)
	- Cortex Agents runs an LLM agent inside [[Snowflake]]. Each agent is a schema-level database object, like a table or a [[Data/Semantic View]]. It names a model, carries instructions, and lists the tools it may call. Given a question, it plans, calls tools, and writes the answer.
	- Hosted by Snowflake; there is no repository to clone.
	- ## Where an agent's source code is
		- The agent **is** its specification: a YAML document passed to `CREATE AGENT <name> FROM SPECIFICATION $$ … $$`. Snowflake stores it as JSON on the object, with numbered versions.
		- `describe agent <db>.<schema>.<agent>` returns what actually runs, in its `agent_spec` column. That is the source of truth.
		- A team that wants the definition in git saves the `CREATE AGENT` script in a repo, but nothing makes Snowflake match the repo unless a deploy job runs the script. An agent edited in Snowsight, or a script that was changed and never run again, leaves the two different. Compare `describe agent` with the file before trusting the file.
	- ## What a specification holds
		- `models.orchestration` — the planning model, such as `claude-sonnet-4-5`, or `auto`.
		- `instructions` — the agent's prompt in four parts: `response` (how to write answers), `orchestration` (how to choose tools, plus domain rules), `system`, and `sample_questions` shown in the chat UI.
		- `orchestration.budget` — seconds and tokens per answer.
		- `tools` — each with a `type`, a `name` and a `description` the model reads when choosing. Types include `cortex_analyst_text_to_sql` (plain English to SQL over a semantic view), `cortex_search` (retrieval over text), `data_to_chart`, and `generic` for custom procedures and functions.
		- `tool_resources` — what each tool points at, such as the semantic view and warehouse for a Cortex Analyst tool.
		- `skills` — SKILL.md packages to load on demand.
	- ## Where the SKILL.md is
		- In [[Claude/Code]], an agent is mostly a prompt and a skill is a `SKILL.md` folder beside the code. A Cortex agent puts that knowledge in three places:
			- **`instructions`**, in the specification. `instructions.orchestration` usually does what a skill body does in Claude Code: it states the domain rules.
			- **The semantic view** its Cortex Analyst tool reads. The metric definitions, synonyms, verified queries and `AI_SQL_GENERATION` instructions live there, and Cortex Analyst reads them on every call. A lot of what a Claude Code skill would explain sits here.
			- **[Agent skills](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-skills)**, which are optional. They use the same `SKILL.md` shape as [[Agent/Skills]]: frontmatter with `name` and `description`, and a Markdown body. The folder sits on a Snowflake stage or in a Git repository connected to Snowflake. The specification's `skills:` list names each one with its path, and the agent fetches the file when it judges it relevant. Scripts a skill runs sit in the same folder and need the code execution tool turned on.
		- A `SKILL.md` in a repo's `.claude/skills/` is a Claude Code or Cortex Code skill. It is not attached to any Cortex agent, even when it carries an agent's name.
	- ## How people reach an agent
		- The agent chat in Snowsight.
		- The [Cortex Agents REST API](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-rest-api).
		- An MCP server object in Snowflake, which exposes agents and SQL as tools to clients such as Claude Code.
	- ## Sources
		- [CREATE AGENT](https://docs.snowflake.com/en/sql-reference/sql/create-agent) — the specification's keys.
		- [Agent skills](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-skills) — SKILL.md on a stage or in a Git repository, attached through the specification.
		- The specifications and the drift between a saved script and a live agent were observed with `describe agent` on 2026-12-04.
