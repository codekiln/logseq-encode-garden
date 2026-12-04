logseq-entity:: [[Logseq/Entity/Software/Project]]
created-by:: [[Snowflake]]
see-also:: [[Snowflake/Snowpipe/Q/How does Snowpipe work?]], [[Snowflake/Cortex/Agents]]

- # [Snowpipe](https://docs.snowflake.com/en/user-guide/data-load-snowpipe-intro)
	- Snowpipe is the part of [[Snowflake]] that loads files into a table soon after they land in cloud storage, such as an S3 bucket, without anyone running a load by hand.
	- Hosted by Snowflake; there is no repository to clone. A team defines its pipes in SQL, often in a repo of migration scripts.
	- ## Its parts
		- A **stage** names a place in cloud storage, such as `s3://bucket/prefix/`, and the storage integration Snowflake uses to sign in to it.
		- A **pipe** is a named `COPY INTO <table> FROM @<stage>` statement, made with [CREATE PIPE](https://docs.snowflake.com/en/sql-reference/sql/create-pipe). Snowpipe runs that statement for each new file.
		- `AUTO_INGEST = TRUE` makes the pipe start on its own when the storage sends a notification that a file arrived. Without it, a program calls the Snowpipe REST API with the file names.
	- ## Limits worth knowing
		- It loads whole files. A row inside a file that was already loaded is not updated when the file changes, unless the file is written under a new name.
		- It remembers which files it loaded, so the same file is not loaded twice, but it forgets after 14 days.
		- It runs on Snowflake-managed compute, billed per second of load time plus a small charge per file, so many tiny files cost more than a few large ones.
		- [Snowpipe Streaming](https://docs.snowflake.com/en/user-guide/snowpipe-streaming/data-load-snowpipe-streaming-overview) is a different product with a similar name: it writes rows straight into a table through an SDK or Kafka, with no files. Amazon Data Firehose delivers to Snowflake this way.
