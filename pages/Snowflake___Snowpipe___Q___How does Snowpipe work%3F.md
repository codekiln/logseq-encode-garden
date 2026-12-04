logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Snowflake/Snowpipe]]

- # How does [[Snowflake/Snowpipe]] work?
	- ## AI Answer
		- Short answer: a file lands in cloud storage, the storage tells Snowflake, and Snowflake runs the pipe's `COPY INTO` statement on that file within about a minute, on its own compute.
		- ### Step by step, for S3 with auto-ingest
			- 1. A program writes a file, such as `incr_2026-12-04.json`, under the prefix a stage points at.
			- 2. S3 sends an event notification to an SQS queue that Snowflake owns. `SHOW PIPES` lists that queue as the pipe's `notification_channel`, and the bucket owner points the bucket's event notification at it. [Automating Snowpipe for Amazon S3](https://docs.snowflake.com/en/user-guide/data-load-snowpipe-auto-s3) walks through the setup.
			- 3. Snowpipe reads the queue, finds the pipes whose stage covers that path, and adds the file to each pipe's list of files to load.
			- 4. Snowflake-managed compute runs the pipe's `COPY INTO` on the file. Rows go into the table, often with `METADATA$FILENAME` and the load time beside the data.
			- 5. Snowpipe records the file in the pipe's load history, so a second notification for the same file does nothing. The history lasts 14 days.
		- ### How to watch it
			- `SELECT SYSTEM$PIPE_STATUS('<db>.<schema>.<pipe>')` says whether the pipe is running and how many files wait.
			- `COPY_HISTORY` in `INFORMATION_SCHEMA` lists each file loaded, with its row count and any error.
			- A file that fails to parse is skipped and logged; it does not stop later files.
		- ### What usually follows
			- Snowpipe only copies. Cleaning the rows is a separate step, often a stream on the raw table that records new rows and a task that runs on a schedule, reads the stream and writes cleaned columns into another table.
		- ### Sources
			- [Introduction to Snowpipe](https://docs.snowflake.com/en/user-guide/data-load-snowpipe-intro) — how a pipe loads files, its load history and its cost.
			- [Automating Snowpipe for Amazon S3](https://docs.snowflake.com/en/user-guide/data-load-snowpipe-auto-s3) — the S3 event notification and SQS queue.
			- [SYSTEM$PIPE_STATUS](https://docs.snowflake.com/en/sql-reference/functions/system_pipe_status) — checking a pipe.
