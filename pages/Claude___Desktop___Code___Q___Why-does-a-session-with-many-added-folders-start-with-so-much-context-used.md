logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[AI/Context/Window]], [[AI/Agent/Manager]]

- # Why does a [[Claude/Desktop/Code]] session with many added folders start with so much context used?
	- ## [[AI Answer]]
		- **Short answer:** the Code tab loads every added folder's instruction files when the session starts. It launches [[Claude/Code]] with a hidden `--instruction-dirs` option that lists the added folders. The command line does the opposite by default: a folder added with `--add-dir` gets file access and loads no `CLAUDE.md`.
		- **Case:** a managing session with one primary repository and twelve added folders (knowledge gardens, dotfiles, work repositories and the ghq root) showed 218.9K of 400K used in `/context`. The added folders cost about 21K of it at start, almost all `CLAUDE.md` files and the files they import. The conversation itself held 114.8K, and MCP tools the desktop app loads up front held 31.5K.
		- **Other harnesses:** [[AI/Agent/Harness/Explanation/What-Loads-Before-the-First-Message]] compares Claude Code with Codex, whose `--add-dir` folders also load no instructions.
		- ### When Claude Code loads a `CLAUDE.md`
			- [[Answer/Official]] from [How CLAUDE.md files load](https://code.claude.com/docs/en/memory#how-claude-md-files-load) and the sections it links:
			- `~/.claude/CLAUDE.md` and `~/.claude/rules/*.md` load at start, before project files ([User-level rules](https://code.claude.com/docs/en/memory#user-level-rules)).
			- `CLAUDE.md` and `CLAUDE.local.md` in the primary folder and every folder above it load at start.
			- A `CLAUDE.md` in a subfolder of the primary folder loads when Claude first reads, writes or edits a file in that subfolder.
			- `@path` imports load with the file that imports them, up to four hops deep ([Import additional files](https://code.claude.com/docs/en/memory#import-additional-files)).
			- `.claude/rules/*.md` without `paths:` load at start; with `paths:`, when Claude touches a matching file ([Path-specific rules](https://code.claude.com/docs/en/memory#path-specific-rules)).
			- Auto memory loads the first 200 lines or 25KB of `MEMORY.md` at start ([CLAUDE.md vs auto memory](https://code.claude.com/docs/en/memory#claude-md-vs-auto-memory)).
			- Folders added with `--add-dir` or `/add-dir` load no instruction files by default ([Load from additional directories](https://code.claude.com/docs/en/memory#load-from-additional-directories)). Their `.claude/skills/` and `.claude/agents/` do load ([Load skills from a directory outside the project](https://code.claude.com/docs/en/skills#load-skills-from-a-directory-outside-the-project)).
			- Folders in `permissions.additionalDirectories` get file access and load nothing.
			- `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` makes `--add-dir` folders load their `CLAUDE.md`, `.claude/CLAUDE.md`, `CLAUDE.local.md` and `.claude/rules/*.md` at start ([Environment variables](https://code.claude.com/docs/en/env-vars#variables)).
			- So a `CLAUDE.md` loading only when Claude reads a file in its folder is true for subfolders of the primary folder, and untrue for folders added in the Code tab.
		- ### How the Code tab loads added folders
			- Observed, undocumented: a running Code tab session's process, `claude` 2.1.335 inside the desktop app, was started with `--instruction-dirs` set to a JSON list of the added folders. The option is hidden from `claude --help`. Its description inside the program: "Load instruction files from these added directories, given as a JSON list of absolute paths. A path that is not also an added directory loads nothing (SDK use only)".
			- The process environment did not set `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD`.
			- The [desktop docs](https://code.claude.com/docs/en/desktop#add-folders-to-a-session) describe adding folders and say nothing of this option.
			- `--instruction-dirs` loads more than the environment variable: in the runs below it followed `@AGENTS.md` imports and read an `AGENTS.md` beside a `CLAUDE.md`, and the variable loaded only the `CLAUDE.md` files.
		- ### Measured start-up context
			- `claude -p "/context" --permission-mode plan` prints the `/context` table without starting a conversation. Claude Code 2.1.337, 2026-12-08, the same primary repository and twelve added folders, 1M-token window:
			- | Run | Total at start | Memory files |
			  |---|---|---|
			  | Primary repository alone | 55.9K | 4.9K, 4 files |
			  | `--add-dir` with the twelve folders | 56.3K | 4.9K, 4 files |
			  | `--add-dir` and `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` | 70.5K | 19.1K, 15 files |
			  | `--add-dir` and `--instruction-dirs`, as the Code tab launches it | 76.7K | 25.3K, 20 files |
			  | Primary repository alone, claude.ai connectors off | 49.9K | 5K |
			  | Home folder, no repository, claude.ai connectors off | 46.7K | 1.7K, 1 file |
			- The `--instruction-dirs` run matched the Code tab panel's 25.3K and 20 memory files. The single largest added file was one repository's 4.4K `CLAUDE.md`; another repository's one-line `@AGENTS.md` pulled in 5.1K through its imports.
		- ### What the other lines of `/context` hold
			- **Skills** stayed at 9.9K in every run. The added folders raised the project skills in the listing from 8 to 153, and Claude Code drops descriptions to fit the listing's budget ([Skill descriptions are cut short](https://code.claude.com/docs/en/skills#skill-descriptions-are-cut-short)). The cost is lost descriptions, with no added tokens.
			- **Custom agents** rose from 4.4K to 4.5K for two project agents in the added folders ([Choose the subagent scope](https://code.claude.com/docs/en/sub-agents#choose-the-subagent-scope)).
			- **MCP tools** were 697 tokens on the command line, because Claude Code defers MCP tool definitions by default and counts only names and server instructions ([Scale with MCP tool search](https://code.claude.com/docs/en/mcp#scale-with-mcp-tool-search)). The Code tab's 31.5K for 43 tools comes from the desktop app; its launch command allows about 40 of its own `ccd_*` session, sidebar and window tools, the likely source. The MCP Tools list in the Code tab's own `/context` would show which.
			- **MCP server instructions** and the deferred tool list cost about 6K for the claude.ai connectors: `ENABLE_CLAUDEAI_MCP_SERVERS=false` took the total from 55.9K to 49.9K.
			- **System prompt** was 3.1K on the command line and 11.1K in the Code tab, which adds its own instructions.
			- **Messages** is the conversation: 7K of hook output and tool announcements at start, 114.8K by mid-morning in the managing session.
		- ### Running a managing agent across many repositories
			- **Start the managing session with no added folders.** With `~/ghq` in `permissions.additionalDirectories`, every repository is readable and editable without loading its instructions. Leaving the folders out saves about 20K at start and keeps 145 project skills from crowding the skill listing. The managing agent reads a repository's `CLAUDE.md` when it needs that repository's conventions.
			- **Start a worker per repository in [[tmux]].** A worker opened in its repository loads that repository's instructions as its primary folder, and its edits follow them. The managing agent keeps only what the worker reports.
			- **Send reading to subagents.** A [[Claude/Code/Subagent]] that reads a log, a pane or a long file returns a summary instead of the whole text ([Isolate high-volume operations](https://code.claude.com/docs/en/sub-agents#isolate-high-volume-operations)). This works on Messages, the largest line.
			- **Trim root `CLAUDE.md` files to pointers.** It saves tokens in every session that opens the repository, a few thousand here. The [costs page](https://code.claude.com/docs/en/costs#reduce-token-usage) suggests moving workflow instructions into skills.
			- **Turn off MCP servers the managing agent does not use.** Deferred claude.ai connectors cost about 6K. The 31.5K the Code tab loads up front is larger; read the Code tab's `/context` before changing anything.
			- **Check `/context` at the start.** `claude -p "/context"` reproduces the table for any combination of folders and flags.
			- **Recommended:** a managing session with no added folders, relying on its `~/ghq` file access, plus a tmux worker per repository for every change. Those two remove the whole added-folder cost and match how work already splits between a managing agent and its workers. Subagents for reading come next, because the conversation filled most of the managing session's context.
