logseq-entity:: [[Logseq/Entity/Term]]
tags:: [[Term]]
see-also:: [[Data/Semantic Layer]], [[Snowflake/Cortex/Agents]], [[Data/Open Semantic Interchange]]

- # Semantic View
	- A semantic view is a [[Snowflake]] database object that sits on top of ordinary tables and says what their columns mean in business terms. It names the logical tables, the joins between them, and three kinds of field: **dimensions** to group and filter by, **facts** that are row-level values, and **metrics** that are declared aggregations such as a completion rate. It can also carry synonyms, verified example queries and free-text instructions for anyone, human or AI, writing SQL against it.
	- You query it with `select * from semantic_view(<view> dimensions … metrics …)`, and Snowflake writes the joins and aggregation from the definitions. [[Snowflake/Cortex/Analyst]] reads the same definitions to turn a plain-English question into SQL.
	- It is a schema-level object, so it gets grants, sharing, and listings in `information_schema` like a table. Snowflake's earlier way to do this was a semantic model YAML file on a stage, which Cortex Analyst still accepts; semantic views replace it for new work, and the YAML format survives as one way to author a semantic view.
	- A semantic view is Snowflake's built-in form of a [[Data/Semantic Layer]]. Other products call the same idea a semantic model ([[Microsoft/Power BI]], [[dbt]] MetricFlow), a metric view ([[Databricks]]), a LookML model with views and Explores (Looker), or cubes and views (Cube). [[Data/Semantic Layer]] compares them.
	- ## Sources
		- [Overview of semantic views](https://docs.snowflake.com/en/user-guide/views-semantic/overview) — Snowflake's definition of dimensions, facts and metrics.
		- [CREATE SEMANTIC VIEW](https://docs.snowflake.com/en/sql-reference/sql/create-semantic-view) — the clauses, including the `AI_SQL_GENERATION` instructions.
		- [Migrating from the legacy stage API to semantic views](https://docs.snowflake.com/en/user-guide/views-semantic/semantic-models-vs-views) — semantic views replacing YAML semantic model files.
		- [Querying semantic views](https://docs.snowflake.com/en/user-guide/views-semantic/querying) — the `semantic_view(...)` syntax.
