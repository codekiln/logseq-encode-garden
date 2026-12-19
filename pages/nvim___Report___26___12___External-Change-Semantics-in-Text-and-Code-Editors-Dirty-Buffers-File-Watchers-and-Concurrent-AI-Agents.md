logseq-entity:: [[Logseq/Entity/ChatGPT/Deep-Research/Report]]
tags:: [[ChatGPT/Deep-Research]]
date-created:: [[2026-12-05 Sat]]
source:: https://chatgpt.com/c/6b1403aa-dd30-83ea-b871-14b13f031eb8
see-also:: [[aider]], [[Claude/Code]], [[Codex/CLI]], [[CRDT]], [[CursorAI]], [[git/worktree]], [[Joplin]], [[LazyVim]], [[LazyVim/Log/26/12/05-Sat]], [[LazyVim/Q/How-can-Neovim-show-outside-changes-to-a-file-as-they-happen-like-Logseq-VS-Code-JetBrains-and-Obsidian]], [[Logseq]], [[nvim]], [[Obsidian]], [[vim]], [[VSCode]], [[Zed]]
- # External-Change Semantics in Text and Code Editors: Dirty Buffers, File Watchers, and Concurrent AI Agents
	- ## Scope, terminology, and principal findings
		- This survey reflects behavior and documentation available on **December 5, 2026**. Evidence is tagged **D** for documented behavior in official documentation or release notes, **S** for behavior visible in source code, **R** for behavior reported in issue trackers, support forums, or maintainer comments, and **U** where the behavior could not be confirmed well enough to state as fact. Where an editor is built on another editor, inherited behavior is separated from the additional behavior of the derivative product. “Autosave” means saving to the actual visited file; Emacs-style recovery auto-save files are called out separately.
		- The most important result for the Neovim use case is that **Neovim itself changed substantially in 0.12**. Current Neovim has `'autoread'` enabled by default and uses libuv filesystem events to detect external changes to loaded files in real time; it no longer depends only on `FocusGained`, shell-command completion, or explicit `:checktime` for ordinary clean-buffer updates. The watcher starts when a buffer is loaded, restarts after a write, and stops when the buffer is deleted or `'autoread'` is disabled. A clean buffer is therefore reloaded promptly. A dirty buffer remains deliberately protected: Neovim detects the conflict and offers reload/keep/write choices rather than merging. [^1] Neovim 0.12.0 was released in 2026 and the release series had reached 0.12.5 by December. [^2]
		- The second major result is that **automatic three-way merging of an externally changed file with an independently dirty editor buffer is still surprisingly rare**. TextMate is the clearest long-standing implementation I found: its maintainer has described the dirty-external-change path as a `diff3` operation using the previously synchronized version as the common ancestor; non-conflicting edits are incorporated automatically and actual conflicts become conflict regions. [^3] JetBrains is actively moving toward essentially this design: the 2026.3 work item for “safely and intelligently merge external file changes with unsaved user edits” describes automatic resolution with an inline conflict resolver, but JetBrains' November 2026 support documentation still describes the shipped behavior as a **File Cache Conflict** rather than an automatic three-way merge. [^4]
		- The third major result is that the AI-editor revolution has **not generally solved this at the filesystem layer**. Instead, it has created an additional, higher-level reconciliation layer. Cursor, Zed, Kiro, Continue, Cline, Junie, current VS Code Copilot, and similar systems track agent-originated changes as “edits,” “working sets,” “pending changes,” checkpoints, or review hunks. That allows per-hunk accept/reject and rollback even though the changed bytes may already be on disk. Current VS Code is unusually explicit about this distinction: the **Copilot harness writes directly to disk from a separate Agent Host process**, then VS Code reconstructs a reviewable working set; pending edits are already the filesystem contents. Terminal commands and scripts can bypass that tracking. [^5] Kiro likewise documents that even in Supervised mode the agent writes changes to disk during tool execution and then tags them for review; rejecting a hunk restores the pre-turn state. [^6]
		- This distinction matters for a Neovim user running Claude Code or Codex in another terminal. An **external CLI agent is just another filesystem writer** unless it speaks directly to Neovim. Neovim can know that the file changed; it cannot know the agent's semantic edit operation, its pre-edit base, or which chunks belong to which agent turn. Once an external tool has serialized a whole new file to disk, a general editor has only three textual states available for principled reconciliation: the last version both parties agreed on, the editor's current dirty buffer, and the new disk contents. That makes a three-way merge the strongest general solution available without agent/editor cooperation.
		- For many-file agent runs, a fourth finding is equally important: the best systems are increasingly **isolating agents rather than attempting live multi-writer reconciliation**. Zed explicitly recommends a Git worktree whenever two agent threads might modify the same files. [^7] Current VS Code's Agents window similarly supports branch/worktree isolation and reviews the resulting session diff before integration. [^8] This is safer than a clever watcher when twenty files are being rewritten concurrently, although it is less fluid for the specific “human and agent co-edit one file now” workflow.
	- ## Desktop editors and IDEs
		- The table compresses the requested six dimensions. “Clean” means the editor buffer has no local unsaved changes. “Dirty” means it does. Latency descriptions such as “immediate” mean event-driven/as soon as the platform watcher is delivered, not a hard real-time guarantee.
		- **VS Code 1.144-era**
			- External detection and clean-buffer behavior: **D/S:** Open files outside a workspace use Node filesystem watching; workspace trees use VS Code's recursive watcher, backed by FSEvents on macOS, `ReadDirectoryChangesW` on Windows, and inotify on Linux. Clean externally changed editors normally refresh promptly. [^9]
			- Autosave: **D:** Off by default. `files.autoSave=afterDelay` defaults to a 1000 ms delay when enabled; focus/window-change modes also exist. [^10]
			- Dirty-buffer external change: **D:** VS Code protects a dirty editor from a blind save. On save conflict it reports that the file is newer, offers **Compare**, and lets the user overwrite or revert/accept disk state. This is a two-version comparison, not an automatic three-way merge. `files.saveConflictResolution` defaults to `askUser`; an optional overwrite setting bypasses the guard. [^11]
			- Agent path and concurrent typing: See the agent table below. The important 2026 change is that Copilot harness writes can be external-to-the-editor process and are then tracked as a working set. [^5]
			- Many-file behavior: Native watcher and SCM layers naturally coalesce project-wide change bursts; agent UI presents a changed-files set and multi-diff rather than twenty independent modal conflicts. [^13]
		- **VSCodium**
			- External detection and clean-buffer behavior: **D/inherited:** Its editing core is the open-source VS Code codebase, so ordinary file-watch/reload/conflict behavior follows Code OSS unless a downstream build patches it.
			- Autosave: Same Code OSS defaults.
			- Dirty-buffer external change: Same Code OSS conflict semantics.
			- Agent path and concurrent typing: Microsoft/GitHub-specific agent integrations are not necessarily shipped identically; extension availability differs.
			- Many-file behavior: Same core watcher semantics.
		- **Cursor**
			- External detection and clean-buffer behavior: **D/inherited:** VS Code-derived baseline for ordinary disk changes.
			- Autosave: VS Code-style configuration plus Cursor-specific settings.
			- Dirty-buffer external change: Ordinary external writers hit the VS Code-style dirty-buffer conflict path.
			- Agent path and concurrent typing: **D/R:** Cursor's Agent applies changes to the workspace and maintains agent checkpoints/review state; inline changes can be accepted/rejected. Reports from 2026 show that some agent writes do not correspond to ordinary VS Code save events, and shell/script writes can bypass Cursor's agent-review metadata. [^14] Concurrent user typing is therefore not a CRDT session: Cursor's agent layer can track/revert its own edits, but arbitrary disk writers remain filesystem conflicts.
			- Many-file behavior: Agent changes are presented as a set; checkpoints cover workspace state and are substantially better suited to multi-file turns than ordinary per-file save-conflict dialogs. [^15]
		- **Windsurf**
			- External detection and clean-buffer behavior: **D/inherited:** VS Code-derived editor behavior is the baseline.
			- Autosave: VS Code-family behavior unless configured otherwise.
			- Dirty-buffer external change: Ordinary external writes use inherited editor conflict machinery; I found no primary documentation showing a special three-way merge for arbitrary disk changes.
			- Agent path and concurrent typing: **D:** Cascade has a structured write path: `pre_write_code` receives a file path plus old/new text edits and may block the write; `post_write_code` runs afterward. This proves that native Cascade edits have provenance the generic filesystem watcher does not. [^16] The structured path does not imply arbitrary shell writes are buffer-native.
			- Many-file behavior: Hooks operate per code-write operation; Cascade supports repository-wide multi-step editing. The product can therefore track an agent batch semantically rather than treating twenty watcher events as unrelated. [^17]
		- **Zed, current 2026 releases**
			- External detection and clean-buffer behavior: **S/D:** Zed has project/file watchers and internal `FileHandleChanged`, `ReloadNeeded`, and reload events in `crates/language/src/buffer.rs`. Linux uses inotify. [^18] Clean external reloads are diff-applied as buffer transactions rather than conceptually replacing the entire editor state; this makes them undoable, though a 2026 issue notes that repeated external rewrites can grow the undo stack. [^19]
			- Autosave: **U:** No universal save-to-original default relevant enough to this conflict model was confirmed in the sources reviewed.
			- Dirty-buffer external change: **S/R:** Zed deliberately suppresses normal external reload while a buffer has unsaved modifications; `file_updated()` updates metadata without blindly replacing dirty text. [^20] It does **not** currently turn arbitrary disk edits into an automatic three-way merge. An atomic-replace watcher bug reported in 2026 could leave an open file stale and later permit a save over newer contents; treat this as a known implementation hazard, not intended semantics. [^21]
			- Agent path and concurrent typing: **D:** Zed Agent records changed files and offers a multi-buffer review with **per-hunk accept/reject** or accept/reject all. Optional `agent.single_file_review` puts those controls inline. [^22] This is agent provenance/review, not generic disk three-way merge.
			- Many-file behavior: **D:** Parallel threads that might touch the same files are explicitly steered into separate Git worktrees; afterward the user reviews and merges the Git diff. [^7] Late-2026 releases also mention performance work for many changed files and large agent edits. [^23]
		- **IntelliJ IDEA / PyCharm / WebStorm and other IntelliJ Platform IDEs, 2026.3**
			- External detection and clean-buffer behavior: **D:** JetBrains has a native VFS watcher, but synchronization is deliberately refresh-oriented. The current setting can refresh when switching back to the IDE/opening a tab; an experimental option refreshes periodically after 15 s of inactivity. [^24] Clean files are reloaded on a VFS refresh.
			- Autosave: **D:** Autosave cannot be completely disabled. Builds, runs, debugging, VCS operations, closing files/projects, and quitting can save. Two extra triggers—application switch and idle timeout—are configurable. [^25]
			- Dirty-buffer external change: **D:** If a VFS refresh sees an external modification while memory is dirty, **File Cache Conflict** offers **Load FS Changes**, **Keep Memory Changes**, and **Show Difference**. The diff has filesystem on one side and memory on the other and allows manual reconciliation. [^26] Critically, JetBrains documented in Nov. 2026 that if no VFS refresh occurs before an IDE-triggered autosave, the stale memory buffer can overwrite the external change without a conflict dialog. [^4] Automatic dirty-buffer merge is an open 2026.3 platform task, not the general shipped path. [^28]
			- Agent path and concurrent typing: Junie/AI Assistant have their own review layer; see below. External Claude Code or another terminal writer still enters via VFS.
			- Many-file behavior: VFS refresh is project-wide, so large agent/git changes are handled as synchronization work rather than a file-by-file polling loop. Conflict UI remains per conflicting document.
		- **Fleet**
			- External detection and clean-buffer behavior: **D/status:** Fleet is no longer a current product for this comparison. JetBrains ended active development/distribution in 2025; its ideas fed into later products including Air. [^29]
			- Autosave: Historical behavior only.
			- Dirty-buffer external change: Historical behavior should not be treated as the design to target in 2026.
			- Agent path and concurrent typing: N/A as a current target.
			- Many-file behavior: N/A.
		- **Sublime Text**
			- External detection and clean-buffer behavior: **D/R:** Sublime has long supported detecting disk changes and silently reloading clean files; `reload_file_on_change` controls the behavior. User/support reports consistently describe dirty documents as prompting rather than silently reloading. [^30]
			- Autosave: **D:** Ordinary continuous autosave is not the default; focus-loss save is configurable.
			- Dirty-buffer external change: **R:** Prompt/reload-vs-keep; no evidence of automatic three-way merging.
			- Agent path and concurrent typing: No first-party coding-agent transaction layer comparable to Zed/Cursor was confirmed. External agents are ordinary writers.
			- Many-file behavior: Project file watchers can absorb many changes; dirty conflicts remain document-local.
		- **Nova**
			- External detection and clean-buffer behavior: **D:** Nova 2026 release notes say tabs indicate when an underlying file has been modified externally, deleted, or trashed. [^31] I did not find authoritative documentation saying that a clean open document is always automatically reloaded immediately.
			- Autosave: **D:** Optional save on tab close or focus change; atomic saving is the default. Atomic save means write temporary file and swap it over the old file. [^32]
			- Dirty-buffer external change: **R, unusually important:** A Dec. 2025 report quotes Panic Support saying Nova **does not warn before saving** a document whose disk file changed after opening; “Revert to Saved” is the practical way to load disk state. The reported sequence can therefore overwrite the external version. [^33] Nova has a comparison view, but it is not documented as the automatic dirty-external conflict resolver. [^34]
			- Agent path and concurrent typing: External agents are filesystem writers.
			- Many-file behavior: No special batch conflict mechanism confirmed.
		- **BBEdit**
			- External detection and clean-buffer behavior: **D:** The documented “Automatically refresh documents as they change on disk” behavior is on by default: clean documents reload automatically. The surviving public manual is older, but its semantics are explicit. [^35]
			- Autosave: **U:** Current ordinary autosave default was not needed for the documented conflict path and was not confirmed from a current manual.
			- Dirty-buffer external change: **D:** If disk and memory both changed, BBEdit asks whether to reload from disk or keep unsaved changes. Reload/Revert is undoable. This is a whole-version choice, not merge. [^35]
			- Agent path and concurrent typing: No first-party agent transaction layer confirmed.
			- Many-file behavior: No distinctive batch conflict interface confirmed.
		- **TextMate 2**
			- External detection and clean-buffer behavior: **D/maintainer:** Historically detects external modification when synchronization occurs, often associated with app/file focus. Clean files reload. [^37]
			- Autosave: **D:** Save-on-focus-loss can be configured; TextMate uses atomic saves. [^38]
			- Dirty-buffer external change: **D/maintainer:** The standout implementation: when the file has changed externally **and** the editor has local changes, TextMate runs `diff3`; non-overlapping edits are merged, and true overlap produces conflict markers/regions. The natural common ancestor is the version from which both local and disk changes diverged. [^3]
			- Agent path and concurrent typing: No modern native agent layer comparable to Zed. An external agent therefore enters through this unusually good generic merge path.
			- Many-file behavior: A batch can be reconciled independently per file; no agent-session abstraction.
		- **Kate**
			- External detection and clean-buffer behavior: **D:** Kate can detect externally modified files and, depending on settings, collect them in a change-handling dialog when the application regains focus. If batch handling is disabled, the prompt can occur as each affected view gains focus. [^39] A newer “Auto reload files on external changes” option has also been reported in 25.08-era builds, but I did not find an equally explicit primary explanation of its dirty semantics. [^40]
			- Autosave: **D:** Optional autosave when focus leaves the editor. [^41]
			- Dirty-buffer external change: **D:** Reload/save/discard choices; no documented automatic three-way merge for dirty buffers.
			- Agent path and concurrent typing: External agents are generic writers.
			- Many-file behavior: **Distinctive:** Kate explicitly has a multi-file external-modification dialog, making Git/agent bursts less modal than one prompt per watcher event. [^39]
		- **Emacs `auto-revert-mode` / `global-auto-revert-mode`**
			- External detection and clean-buffer behavior: **D:** Auto Revert automatically refreshes changed visited files; Global Auto Revert applies it across file buffers. Implementation may use file notifications where supported and periodic checks as needed, but the user-visible contract is periodic/automatic freshness rather than a save-time-only check. [^43]
			- Autosave: **D:** Traditional Emacs auto-save normally writes a separate recovery file, **not the visited file**, precisely so half-finished edits do not become the canonical file. [^44]
			- Dirty-buffer external change: **D:** Auto Revert **will not revert a buffer with unsaved changes**. On an eventual save, Emacs checks the visited file's modification time and warns if disk changed. [^43] No default automatic three-way merge.
			- Agent path and concurrent typing: External agents are ordinary writers unless an Emacs package integrates them through buffer edits.
			- Many-file behavior: Global Auto Revert naturally covers all loaded file buffers; dirty ones are skipped rather than destroyed.
		- **Vim**
			- External detection and clean-buffer behavior: **D:** `'autoread'` reloads a clean file once Vim performs an external-change check. Checks occur after several editor/shell events, can be forced with `:checktime`, and can be wired to `FocusGained`; unlike Neovim 0.12, traditional Vim documentation does not promise a per-buffer native event watcher that makes every external change immediate. [^46]
			- Autosave: **D:** `'autowrite'` exists but is off by default and is command-transition based, not an always-on delayed autosave.
			- Dirty-buffer external change: **D:** Dirty buffer + changed disk is protected; `FileChangedShell`, `v:fcs_reason`, and `v:fcs_choice` let scripts choose `reload`, `edit`, `ask`, or handle it themselves. A write checks the timestamp and warns before overwriting. [^47] No built-in textual merge.
			- Agent path and concurrent typing: External agents are generic disk writers.
			- Many-file behavior: `:checktime` can scan all loaded buffers, but no transaction groups twenty agent edits.
		- **Neovim 0.12.x**
			- External detection and clean-buffer behavior: **D:** `'autoread'` is **on by default** and now uses `uv_fs_event_t` events; loaded files are detected and reloaded promptly without waiting for focus or `:checktime`. Watchers are lifecycle-managed automatically. [^1]
			- Autosave: **D:** `'autowrite'` is off by default; no general delayed save-to-file feature is enabled by default. [^48]
			- Dirty-buffer external change: **D:** Dirty buffers still do not get merged. File-change detection invokes `FileChangedShell`/warning; `v:fcs_choice` can ask, reload, edit, or leave everything to the autocommand. Saving a changed-on-disk file warns unless forced. [^49]
			- Agent path and concurrent typing: External Claude Code/Codex processes remain disk writers. Neovim has no first-party agent-edit transaction protocol.
			- Many-file behavior: Watchers cover all loaded buffers; batch semantics remain independent buffer refreshes rather than an atomic workspace edit.
		- **Helix**
			- External detection and clean-buffer behavior: **D/R:** As of 2026, the documented commands still expose `:reload`/`:reload-all` to discard in-memory state and reload from source; automatic file-watcher/reload has remained a requested feature rather than a mature cross-platform core behavior. [^50]
			- Autosave: **D:** Atomic save is configurable and is enabled by the editor's documented configuration. [^51]
			- Dirty-buffer external change: **R/D:** External divergence is generally discovered around save/reload rather than continuously reconciled. `:reload` explicitly discards changes. A proposed three-way merge has appeared in discussion but was not the shipped generic behavior. [^52]
			- Agent path and concurrent typing: External agents are disk writers.
			- Many-file behavior: `:reload-all` exists, but it discards rather than merges a batch.
		- **Kakoune**
			- External detection and clean-buffer behavior: **D/S:** Built-in `autoreload` is `yes|no|ask`; `fs_check_timeout` defaults to **500 ms** between filesystem checks while in normal mode. [^53] This is explicit polling, not an OS watcher.
			- Autosave: **U:** No always-on save-to-original default comparable to VS Code autosave was identified.
			- Dirty-buffer external change: **D:** `autoreload=ask` is the conservative default path; `yes` can reload, `no` retains memory. No built-in three-way merge.
			- Agent path and concurrent typing: External agents are disk writers.
			- Many-file behavior: Polling is buffer-oriented; no agent-turn batch abstraction.
		- **Lapce**
			- External detection and clean-buffer behavior: **U:** Lapce has filesystem/project infrastructure and active Git-diff work, but I could not confirm from current official documentation or a sufficiently clear current source path the exact semantics for a dirty open file changed externally. Its 0.4.x-era changelog does not establish a TextMate-like merge path. [^54]
			- Autosave: **U.**
			- Dirty-buffer external change: **U:** No basis to claim automatic three-way merge.
			- Agent path and concurrent typing: Agent-specific concurrent editing behavior not confirmed.
			- Many-file behavior: Current source-control work handles changed-file sets, but that is not evidence of external dirty-buffer reconciliation.
		- **Notepad++**
			- External detection and clean-buffer behavior: **D:** “File Status Auto-Detection” can periodically check the active document or all open documents. [^55]
			- Autosave: **D:** Not a delayed save-to-original model by default; Notepad++ has session/backup facilities that should not be confused with autosaving the original.
			- Dirty-buffer external change: **D:** Default detection prompts whether to reload from disk or keep the current Notepad++ version. `Update silently` instead reloads automatically. [^55] No merge base or automatic merge.
			- Agent path and concurrent typing: External agents are ordinary writers.
			- Many-file behavior: “Enable for all open files” lets the periodic detector cover a batch, but each dirty document is still a two-version problem.
		- Several points from this table are easy to miss. First, **watcher sophistication and conflict sophistication are independent**. Neovim 0.12 has excellent low-latency detection but retains conservative dirty-buffer semantics. JetBrains has a sophisticated project VFS yet, as of November 2026, can still encounter a stale-buffer overwrite if the VFS has not refreshed before an autosave trigger. [^4] TextMate's watcher architecture is less noteworthy, but its dirty-buffer merge policy is much stronger.
		- Second, **atomic saves make naive file watching harder**. Nova documents the common pattern precisely: write a new temporary file, delete/replace the old path, and rename/swap the new object into place. [^32] A watcher attached to the old inode/file handle can therefore stop observing the pathname after replacement. Zed had a 2026 report of exactly this class of stale-handle failure with external atomic replacement. [^21] A robust implementation should watch the **parent directory and pathname**, not assume the inode representing the file remains stable.
	- ## Plain-file note-taking and Markdown editors
		- The plain-file category splits into two fundamentally different designs. Obsidian, Typora, Zettlr, MarkText, Foam, Dendron, iA Writer's external-file modes, and Ulysses External Folders have real filesystem files in play. Joplin normally does **not** expose its database notes as continuously canonical Markdown files; its external-edit feature creates a watched external-edit file and imports the result. Bear is database-backed, so ordinary “another process changed the same Markdown file” semantics do not apply to its native notes.
		- **Obsidian**
			- External-change and clean behavior: **R:** Obsidian's local-first vault files do reflect changes made by external programs, generally quickly. Reports and debugging discussions indicate filesystem-watch behavior and also show that Windows/burst-heavy vault changes can occasionally be missed or delayed. [^57] I did not find sufficiently precise current primary documentation to promise an exact watcher API or latency.
			- Autosave: Obsidian persistently writes editing changes as part of normal operation, but an exact 2026 documented delay/default suitable for a comparative benchmark was not found, so I am not assigning a number.
			- Dirty/external conflict: **U:** I did not find authoritative documentation showing a generic three-way merge between an unsaved Obsidian editor state and an arbitrary local external rewrite. Obsidian Sync has conflict handling, but that is a **sync protocol**, not evidence for the local filesystem-watcher path. [^58]
			- Batch / caveats: Large/bursty vault changes are where watcher reliability reports matter most.
		- **Logseq**
			- External-change and clean behavior: **R:** Logseq watches graph files and detects external modifications.
			- Autosave: Logseq normally persists page edits to graph files, but exact timing varies by architecture/version.
			- Dirty/external conflict: **R:** The familiar conflict UI is a whole-page choice: when the underlying file changes while Logseq has another version, users have reported a dialog asking which version to keep. [^59] It is not a structural per-hunk or automatic three-way merge.
			- Batch / caveats: Large graph and sync-related changes can generate multiple conflicts; there is no evidence that this turns into a workspace-level semantic merge.
		- **Typora**
			- External-change and clean behavior: **D:** Typora is a direct Markdown-file editor and has “Reload from Disk” functionality; its folder tree includes file watching. [^60]
			- Autosave: **D:** macOS relies heavily on system document autosaving. On Windows/Linux, Typora's optional autosave has been documented with a five-minute default interval when enabled. [^61]
			- Dirty/external conflict: **R:** 2026 issue reports show a Save-vs-Revert conflict dialog for dirty local state plus external change; a reported SMB bug made Revert restore an older in-memory/open-time version rather than the expected disk version. [^62] No automatic three-way merge confirmed.
			- Batch / caveats: Network/cloud filesystems are less reliable than ordinary local paths; watcher-related cloud-sync issues are reported. [^63]
		- **iA Writer**
			- External-change and clean behavior: **D:** iA Writer is explicitly file-oriented and its release history mentions improvements to external-file-change handling. [^64]
			- Autosave: **D:** iA Writer documents that files are always saved automatically. [^65]
			- Dirty/external conflict: **U:** I could not confirm a current, platform-independent description of the exact dirty-vs-external conflict algorithm, much less a three-way base.
			- Batch / caveats: Exact burst semantics unconfirmed.
		- **Zettlr**
			- External-change and clean behavior: **D:** Zettlr 3.x added an “Always reload remote changes” behavior and revised its persistence architecture. [^66]
			- Autosave: **D:** Autosave modes include Off, immediate after roughly 250 ms, and delayed; the documented delayed default is 5 seconds. [^66]
			- Dirty/external conflict: **R:** Reports from 2025 indicate that when an external disk version is offered and the user elects to read it, unsaved local edits can be lost and may no longer be in undo history. [^67] No general three-way merge confirmed.
			- Batch / caveats: Continuous autosave makes conflicts less frequent but also shrinks the interval in which “ours” exists only in memory.
		- **MarkText**
			- External-change and clean behavior: **S/D:** MarkText uses a Chokidar-based watcher; a 2026 maintainer explanation says a clean file with Auto Save enabled is silently reloaded when the watcher sees an external edit. [^68]
			- Autosave: **S:** Preference defaults show autosave **off** with a 5000 ms delay when enabled. [^69]
			- Dirty/external conflict: **R/D release notes:** Genuine external changes while local state is dirty prompt for review rather than silently replacing the buffer. A 2026 regression caused edits typed after an autosave notification to be lost on reload; 0.24.0-rc.3 notes a fix preserving later edits while still prompting for genuine external changes. [^70]
			- Batch / caveats: The repeated-notification bug is a useful example of why external-change state must be generation-based, not just boolean “changed.”
		- **Foam**
			- External-change and clean behavior: **D:** Foam is a VS Code-based Markdown/PKM layer, so the canonical editor semantics are Code OSS's watcher, autosave, and save-conflict behavior rather than a separate Foam filesystem engine. [^71]
			- Autosave: Inherits VS Code setting/default.
			- Dirty/external conflict: Inherits VS Code dirty conflict; no Foam-specific three-way merge confirmed.
			- Batch / caveats: Inherits workspace-wide watcher behavior.
		- **Dendron**
			- External-change and clean behavior: **D/status:** Dendron is a local-first Markdown VS Code/VSCodium extension, but active development has ceased and the project is maintenance-only. [^72] Its file-watching architecture historically used VS Code/engine watcher mechanisms. [^73]
			- Autosave: Primarily inherited VS Code persistence behavior.
			- Dirty/external conflict: No distinct current three-way merge mechanism.
			- Batch / caveats: Treat as historical/maintenance-only rather than a 2026 design leader.
		- **Joplin external editor**
			- External-change and clean behavior: **D:** Joplin normally stores notes in its own database. `Ctrl/Cmd+E` opens a note in an external editor. [^74] **R/log evidence:** Joplin creates an `edit-<id>.md` file, runs `ExternalEditWatcher`, and imports changes made to that file. [^75]
			- Autosave: Persistence is split: the external editor decides when the temporary Markdown file is saved; Joplin then notices/imports it.
			- Dirty/external conflict: This is not two independent editors directly owning one canonical Markdown file. Joplin is effectively the bridge between a database note and a watched scratch representation. A 2024 report warns that restarting Joplin stops external editing, so unsaved changes still present only in the external editor can be lost if the lifecycle is mishandled. [^76]
			- Batch / caveats: Each external-edit file is independently watched.
		- **Bear**
			- External-change and clean behavior: **D:** Native Bear notes are database-backed rather than ordinary Markdown files. Bear documentation warns against directly modifying its database while the app is running. [^77]
			- Autosave: App-managed.
			- Dirty/external conflict: Generic “agent rewrote the same Markdown path” is **not applicable** to native Bear notes. Exported files are copies, not the live note object.
			- Batch / caveats: N/A.
		- **Ulysses**
			- External-change and clean behavior: **D:** The normal Ulysses library is application-managed, but **External Folders** expose Markdown/plain-text documents that can also be modified by other applications. [^78] “Open Files” also writes edits back to the original file. [^79]
			- Autosave: Application-managed autosave is central to Ulysses.
			- Dirty/external conflict: **U:** I did not find a sufficiently precise current description of a simultaneous dirty-editor/external-write merge algorithm for External Folders. Do not assume it performs a TextMate-style three-way merge.
			- Batch / caveats: External Folder syncing is the relevant multi-file mode.
		- The notable negative finding here is that **plain-file knowledge tools are generally worse at this than agent-centric code editors**. Their common strategies are “save frequently enough that dirty state is rare,” “watch the path and reload,” or “present two whole versions.” Logseq's whole-page choice is therefore not an oddity; it is a representative endpoint of a design that lacks a preserved common ancestor and a structured edit log.
	- ## AI-agent editors, extensions, and CLI agents
		- AI integrations need a different taxonomy because “the file changed externally” may no longer describe the internal architecture. An integrated agent can submit a semantic edit to an editor API, write a patch through a tool, call a separate agent-host process that writes disk, invoke shell commands that bypass the editor, or work in another Git worktree entirely. Those routes have different concurrency semantics even inside the same product.
		- **VS Code GitHub Copilot, Copilot harness, VS Code 1.144 / Dec. 2026**
			- How native agent edits are applied and reviewed: **D:** This changed significantly in late 2026. The Copilot harness runs through a separate Agent Host and **writes edits directly to disk**. VS Code records supported edit-tool changes in a **working set**. Pending edits are already on disk. In 1.144, per-change and per-file **Keep/Undo** review shipped, enabled by default behind the experimental `chat.editor.workingSet.enabled`. [^5]
			- What happens if the person edits concurrently: User edits can coexist with the editor's change tracking, but this is not a CRDT guarantee between human keystrokes and the agent host. The safe interpretation is that VS Code tracks agent-originated diffs against its working set and lets the human keep/undo them. The documentation does **not** promise conflict-free simultaneous character-level co-editing.
			- What arbitrary terminal/script writes do: **D:** Terminal commands, scripts, MCP tools, and other untracked routes can modify files without appearing in the working set. Source Control or ordinary file-conflict machinery is then the backstop. [^13]
			- Batch behavior: **D:** Working set and multi-diff cover all files in a turn/session. Checkpoints are enabled by default for supported sessions. Worktrees are available for stronger isolation. [^13]
		- **VS Code Claude/Codex harnesses**
			- How native agent edits are applied and reviewed: **D:** Current VS Code explicitly distinguishes them from the Copilot working set. Claude/Codex harness sessions review **saved changes in diffs** rather than the Copilot Keep/Undo working-set model. [^13]
			- What happens if the person edits concurrently: Same caveat: edits are saved workspace state, not a shared CRDT buffer.
			- What arbitrary terminal/script writes do: Shell writers remain filesystem changes.
			- Batch behavior: Multi-diff/session review; worktree/session isolation where supported.
		- **Cursor Agent**
			- How native agent edits are applied and reviewed: **D/R:** Cursor presents agent diffs and checkpoints, and can accept/reject agent changes. Agent changes are applied to the actual workspace rather than living solely in a disconnected proposal buffer. [^83]
			- What happens if the person edits concurrently: Cursor can track the agent's own edit provenance, but no documented OT/CRDT contract makes simultaneous typing in exactly the same region conflict-free.
			- What arbitrary terminal/script writes do: **R:** Shell/script writes can bypass inline agent-review metadata; they still appear as ordinary Git/disk differences. [^84]
			- Batch behavior: Checkpoints and agent-review UI span multiple files.
		- **Windsurf Cascade**
			- How native agent edits are applied and reviewed: **D:** Cascade uses a structured edit tool whose hook payload contains `old_string` and `new_string`; `pre_write_code` can veto it and `post_write_code` sees what was written. [^16]
			- What happens if the person edits concurrently: This gives Windsurf much more context than a bare watcher, but I found no primary claim of CRDT-style simultaneous same-range editing.
			- What arbitrary terminal/script writes do: Terminal commands are a separate action path and can produce generic filesystem changes.
			- Batch behavior: Cascade's trajectory is repository-wide and hooks run for each structured write, making provenance available for batches.
		- **Zed Agent Panel**
			- How native agent edits are applied and reviewed: **D:** Agent edits appear as a changed-file set and can be reviewed in a special multi-buffer. Every change hunk, or the entire set, can be accepted/rejected; inline review is optional. [^22]
			- What happens if the person edits concurrently: Agent-originated edits are integrated enough to have hunk identity, but generic external changes are still governed by Zed's ordinary dirty-buffer rules. Zed does not claim that an external agent process and human keystrokes share a CRDT merge session.
			- What arbitrary terminal/script writes do: Ordinary disk watcher path; atomic replacement bugs have existed. [^21]
			- Batch behavior: Zed's preferred answer to simultaneous agents is **worktree isolation**, not live multi-writer merge. [^7]
		- **JetBrains AI Assistant / Junie**
			- How native agent edits are applied and reviewed: **D:** Junie shows modified files in a diff viewer and permits rolling back one file or all changed files. AI Assistant documentation similarly exposes review/edit/revert workflows around generated changes. [^86]
			- What happens if the person edits concurrently: Native agent changes have provenance unavailable to an external script, but the underlying IntelliJ Document/VFS problem still exists for independent writers.
			- What arbitrary terminal/script writes do: External CLI agents hit JetBrains VFS and the File Cache Conflict path described above.
			- Batch behavior: Junie has explicit changed-files views and bulk rollback.
		- **Claude Code IDE integration — VS Code / JetBrains**
			- How native agent edits are applied and reviewed: **D:** Claude Code's IDE integrations provide richer file/diff presentation than a bare terminal session, including inline or IDE diff views, but Claude Code remains capable of directly editing workspace files. [^87] Claude Code also snapshots files it edits for checkpoint/rewind.
			- What happens if the person edits concurrently: **R:** Users have specifically requested Copilot-style post-edit Keep/Undo because Claude Code changes are commonly applied immediately once the edit operation is permitted; its diff approval model is not identical to a persistent editor working set. [^88]
			- What arbitrary terminal/script writes do: A separately running `claude` process that writes a file is, from Neovim's perspective, simply an external filesystem writer.
			- Batch behavior: Claude's checkpoint mechanism covers agent-authored file state; Git remains the more inspectable cross-tool history.
		- **Aider**
			- How native agent edits are applied and reviewed: **D:** Aider writes actual files and tightly integrates with Git. Before editing a file that already has uncommitted **on-disk** changes, Aider normally commits those preexisting changes; each Aider edit is then committed separately. `/undo` can revert the last Aider change. [^89]
			- What happens if the person edits concurrently: Crucially, Aider cannot protect edits that exist **only in another editor's dirty buffer**. Its “dirty file” protection sees Git/filesystem state, not unsaved Neovim text.
			- What arbitrary terminal/script writes do: Aider itself is the external writer.
			- Batch behavior: Git commits give unusually strong batch provenance and rollback, but not live buffer merge.
		- **Cline**
			- How native agent edits are applied and reviewed: **D:** Cline normally proposes actions and asks permission before mutating operations unless permissions are loosened. Tasks create Git-based checkpoints for file changes. [^90] Its editor integrations expose diffs/review around edits.
			- What happens if the person edits concurrently: Because edits are proposal/tool operations, Cline can preserve an agent change as a reviewable unit. No OT/CRDT guarantee for simultaneous same-buffer typing was documented.
			- What arbitrary terminal/script writes do: A terminal command Cline executes can modify files outside its normal edit tool; then ordinary workspace/Git review is needed.
			- Batch behavior: Checkpoints capture multi-file task state.
		- **Continue Edit**
			- How native agent edits are applied and reviewed: **D:** Continue's targeted Edit mode uses the **current editor selection and current file**, streams a proposed diff inline, and allows accept/reject of each proposed edit or all edits. [^91] This is the clearest example of routing an AI modification through an editor-native proposal rather than discovering it afterward on disk.
			- What happens if the person edits concurrently: Human context is the editor buffer that seeded the operation. If the buffer changes while generation is in flight, the extension still needs to reconcile the generated patch against the new state; no CRDT claim is made.
			- What arbitrary terminal/script writes do: Continue Agent also has terminal tools; those can write independently.
			- Batch behavior: Targeted Edit is usually local. Agent mode's `edit_existing_file` and `view_diff` tools support broader turns. [^92]
		- **Continue Agent**
			- How native agent edits are applied and reviewed: **D:** `edit_existing_file` is a built-in tool; users normally give permission unless tool policy is Automatic. `view_diff` is separately available. [^92]
			- What happens if the person edits concurrently: Structured tool edits are easier to review than arbitrary disk mutations, but not synchronous shared-buffer OT.
			- What arbitrary terminal/script writes do: Terminal tool is a separate route.
			- Batch behavior: Multiple tool calls can affect multiple files in one task.
		- **Kiro, Nov./Dec. 2026**
			- How native agent edits are applied and reviewed: **D:** Kiro is unusually explicit. In both Autopilot and Supervised modes, the agent writes changes to disk during execution. In **Supervised**, it then pauses after the turn and exposes a diff with per-file and **per-hunk accept/reject**, including inline discussion. Reject restores the pre-turn version. [^6]
			- What happens if the person edits concurrently: This solves review granularity, not true simultaneous editing. A human edit that overlaps a pending agent hunk still needs the product's patch/revert bookkeeping to decide what rejection means; there is no documented CRDT contract.
			- What arbitrary terminal/script writes do: Commands can change files independently of the structured agent-edit list.
			- Batch behavior: Consecutive changes to a file may be batched; the UI offers View All Changes, Accept/Reject All, and checkpoints. [^94]
		- **Void**
			- How native agent edits are applied and reviewed: **D:** Void is VS Code-powered and introduced agent diff/checkpoint mechanisms in its 2025 beta-era changelog. [^95]
			- What happens if the person edits concurrently: No independently documented CRDT-like concurrency semantics found.
			- What arbitrary terminal/script writes do: Inherits generic Code OSS disk behavior for untracked writers.
			- Batch behavior: Checkpoints are the relevant multi-file recovery primitive.
		- Two architectural distinctions deserve emphasis.
		- **“Diff review” does not necessarily mean “the edit has not happened yet.”** Continue Edit can genuinely behave as an editor-native proposal, while current Copilot and Kiro explicitly say that the new contents are already on disk during review. [^96] Cursor and Zed similarly use review metadata layered over workspace modifications. From the perspective of a second editor such as Neovim, those files have changed whether or not the AI editor calls them “pending.”
		- **Agent checkpoints are not merge bases in the TextMate sense.** They are rollback snapshots. A three-way merge base must correspond to the last common text from which **both** the human's current dirty buffer and the new disk version descended. A checkpoint from the beginning of an AI turn may happen to be such a base, but only if it is exactly the version Neovim had synchronized before the user began their unsaved edits. Git `HEAD` is often not that version.
	- ## The major design families and what they trade off
		- ### Watch, auto-reload clean buffers, stop at dirty buffers
			- This is the dominant conventional design: VS Code, modern Neovim, Sublime Text, BBEdit, Emacs Auto Revert, much of Kate, Notepad++, and many Markdown editors fit some variation of it. A watcher or poller establishes that disk has changed. If the buffer is clean, disk wins automatically because there is nothing to lose. If it is dirty, the editor refuses to decide.
			- The advantages are excellent safety and a simple invariant: **never silently destroy an unsaved user edit merely because the path changed**. The disadvantages become stark with agents. A human can create an unsaved edit in ten seconds; an agent can rewrite another fifteen regions of the same file during those ten seconds. The editor now presents a binary choice even though perhaps 98% of both versions are independently mergeable.
			- Neovim 0.12 is now a strong implementation of the *detection* half of this design. Its remaining weakness is the *reconciliation* half. [^1]
		- ### Poll or refresh on interaction boundaries
			- Traditional Vim, Kakoune, JetBrains' VFS synchronization policy, Notepad++, older TextMate behavior, and parts of Kate/Emacs use interaction boundaries or periodic checks rather than treating every filesystem event as something that must immediately mutate the editor. Kakoune makes the model unusually explicit with its 500 ms normal-mode filesystem check interval. [^53] JetBrains refreshes on IDE/tab focus or, optionally, after 15 seconds inactive. [^24]
			- This has a legitimate advantage: filesystem events are noisy, lossy, duplicated, and platform-specific. Editors can debounce work and synchronize at moments when changing a buffer is less disruptive. The cost is the exact race described by JetBrains in November 2026: if disk changes and the IDE **saves before a refresh notices**, stale memory can overwrite the external version. [^4] For agent workflows, long refresh intervals are therefore increasingly hard to defend.
		- ### Whole-version conflict choice or two-way diff
			- BBEdit, Logseq, Notepad++, JetBrains File Cache Conflict, Typora's reported conflict UI, and VS Code's ordinary save-conflict path all ultimately treat the problem as two competing current versions. Some show a two-pane diff first; some simply ask “disk or mine?”
			- A two-way diff is useful for inspection but contains insufficient information for a principled automatic merge. Given only:
			- `ours = user dirty buffer`
			- `theirs = current disk file`
			- the editor cannot reliably distinguish an unchanged region from two independently modified regions that happen to differ. It lacks the ancestor.
			- JetBrains' **Show Difference** is better than a whole-page Logseq choice because the human can manually merge desired lines, but its documented File Cache Conflict view still starts from filesystem-versus-cache, not a general automatic ancestor-based merge. [^26]
		- ### Automatic three-way merge against the last synchronized base
			- This is the approach most directly aligned with the requested Neovim behavior.
			- Maintain:
			- `base` = exact file text last known to be synchronized by both editor and disk
			  `ours` = current editor buffer, possibly dirty
			  `theirs` = newly read disk contents
			- Then compute a three-way merge:
			- `merge(base, ours, theirs)`
			- If the user changed paragraph A while Claude changed paragraph B, both modifications can be incorporated automatically. The user sees nothing except the agent's change appearing. If both changed the same lines incompatibly, only that overlap becomes a conflict.
			- **TextMate is the strongest confirmed general-purpose implementation in this survey.** Its maintainer explicitly describes invoking `diff3` when an externally changed file also has local modifications. [^3] JetBrains' open 2026.3 work is moving in this direction, but its own support page still presents it as planned work. [^4]
			- This is much better than a whole-version choice, but still has limits. Line-oriented diff3 can conflict unnecessarily when two parties alter nearby syntax; it does not understand AST structure; and once a conflict exists, later external writes need careful rebasing rather than blindly running another merge over partially resolved conflict markers.
		- ### Route agent edits through the editor's edit model
			- Continue Edit is a strong example. The model receives the buffer content, produces a modification targeted at the editor range, and the extension presents it inline for accept/reject. [^91] Older/local VS Code agent architectures also applied edits through VS Code's editor APIs; Microsoft's November 2026 Copilot-harness post explicitly contrasts that with the new architecture, where the separate Agent Host writes disk and VS Code had to rebuild tracking around those writes. [^5]
			- Routing edits through the buffer is excellent because the editor can preserve cursor positions, undo groups, extmarks/diagnostics, and the precise identity of every agent operation. If the user types before an agent patch is applied, the patch can be rebased or rejected based on buffer version numbers.
			- The limitation is ecosystem scope. It only works when the agent cooperates with the editor. Your Claude Code and Codex processes in other terminal windows do not naturally call `nvim_buf_set_text`; they write paths.
		- ### Per-hunk review over an already-modified workspace
			- Zed, Copilot 1.144, Kiro, Cursor, and several extensions solve a different problem: *the agent is trusted to edit the working tree, but the human wants granular review and rollback*. Zed lets the human accept/reject each hunk in a multi-buffer agent review. [^22] Copilot tracks supported tool edits and offers Keep/Undo per change even though the edits are already saved. [^13] Kiro Supervised tags on-disk edits for per-hunk review and restores rejected ones. [^6]
			- This avoids “pick one whole file” and scales well to twenty-file agent runs. But it is **not automatically a solution to dirty-buffer divergence in another editor**. The second editor still needs either a three-way merge or a shared edit protocol.
		- ### Operational transformation or CRDT
			- OT/CRDT is the theoretically strongest solution for true concurrent character-level editing: represent both human and agent changes as operations on a shared replicated document, transform/rebase concurrent operations, and derive the same final buffer on every participant.
			- It is important not to overstate how much of the 2026 editor ecosystem actually does this for **filesystem writers**. Collaborative editors may internally use operational/replicated text structures, and Zed has sophisticated collaborative buffer machinery, but an external `rename("tmp", "foo.md")` is not an OT operation. Once Claude Code writes a complete replacement file, the editor has lost the operation history needed for conflict-free transformation. None of the ordinary filesystem paths surveyed here turns arbitrary external writes into a shared CRDT automatically.
			- An agent could participate in such a system only if it used an editor RPC/protocol instead of writing the filesystem directly.
		- ### Isolate the agent in a worktree
			- For many-file or multiple-agent changes, isolation is often stronger than merging. Zed explicitly tells users to create a separate Git worktree when threads may edit the same files. [^7] VS Code's current agent infrastructure likewise supports worktrees and session diff review. [^8]
			- Mechanically, the human keeps editing checkout H while the agent edits checkout A. Integration happens at the Git level once the agent finishes, where a mature three-way merge has an actual commit/base graph. This completely removes watcher races during the agent run.
			- The trade-off is interactivity. You do not see agent changes materialize beside your cursor as they happen. For long autonomous tasks, this is usually good. For “Claude fixes the function I'm staring at while I continue writing a nearby paragraph,” it is too isolated.
	- ## What a high-quality Neovim implementation should do
		- For the workflow in the question, the strongest practical design is a **hybrid of Neovim 0.12's real-time watcher, a persistent last-synchronized base, automatic three-way merge, and an inline/per-hunk conflict UI**. It should not implement Logseq's whole-version picker, and it should not simply set `v:fcs_choice='reload'`.
		- ### Use Neovim 0.12's watcher as the default signal, with directory-level watching where stronger guarantees are needed
			- On 0.12.x, first use the core feature rather than recreating it:
			- ```vim
			  set autoread
			  ```
			- That now gives clean buffers prompt watcher-driven updates. Neovim documents that the implementation is partially driven by `uv_fs_event_t` and manages watcher lifecycle around load/write/delete. [^1]
			- For a plugin that needs complete control over the dirty-buffer merge path, `vim.uv.new_fs_event()` is still useful. The important implementation choice is to **watch the parent directory**, then filter events by basename, instead of watching the file object itself. Atomic-save patterns replace the file object; Nova explicitly documents that save strategy, and Zed's atomic-replacement bugs show why an inode-bound watcher can become stale. [^32]
			- A robust watcher loop should therefore treat an event only as a hint:
			- ```text
			  fs event
			      ↓
			  debounce/coalesce by canonical path
			      ↓
			  vim.schedule(...)
			      ↓
			  stat path
			      ↓
			  read bytes
			      ↓
			  hash contents
			      ↓
			  compare with last accepted disk generation
			  ```
			- Do not infer a meaningful content change from mtime alone. Neovim itself already rereads and compares text when timestamps differ but contents may not. [^1]
			- Atomic replace also creates a transient state in which the target path may briefly disappear. A plugin should tolerate `ENOENT`, retry after a short debounce, and process the eventual replacement rather than interpreting the gap as a definitive deletion.
		- ### Preserve an exact merge base for every loaded file
			- On `BufReadPost` and every successful `BufWritePost`, capture:
			- ```text
			  base_text
			  base_hash
			  disk_generation
			  path
			  stat identity if useful (dev/inode, size, mtime)
			  ```
			- The **text**, not Git `HEAD`, is the essential state. Imagine:
			- ```text
			  Git HEAD = A
			  Neovim reads B
			  user types locally: B → O
			  Claude reads/writes B → T
			  ```
			- The valid merge is:
			- ```text
			  merge(B, O, T)
			  ```
			- not:
			- ```text
			  merge(A, O, T)
			  ```
			- Using `HEAD` would invent conflicts from changes that both participants already shared.
			- The base should represent the last disk generation incorporated into the in-memory buffer. If the first agent write `T1` merges cleanly with local buffer `O1`:
			- ```text
			  B0 + O1 + T1  →  M1
			  ```
			- apply `M1` to Neovim **without writing it back automatically**. Neovim remains dirty. Then update the synchronization relation to:
			- ```text
			  base:= T1
			  ours:= M1
			  ```
			- If Claude subsequently writes `T2`, merge:
			- ```text
			  merge(T1, M1, T2)
			  ```
			- This is what lets a human keep typing while several external edits arrive sequentially.
			- If the first merge produces an unresolved conflict, do **not** advance the base as though the conflict had been accepted. Freeze the unresolved merge state and record the newest incoming `theirs` generation. New writes can then supersede the pending remote side or trigger a re-merge once the user resolves the overlap. Blindly chaining merge-on-conflict is how conflict markers become part of the supposed ancestor and the state machine collapses.
		- ### Use `FileChangedShell` as notification/control, not as the place to perform complex edits
			- `FileChangedShell` exposes why Neovim thinks the file changed. `v:fcs_choice` permits `reload`, `edit`, `ask`, or the empty string, where the autocommand promises to handle the event itself. [^49]
			- For a merge plugin, the right pattern is roughly:
			- ```text
			  FileChangedShell:
			      set v:fcs_choice = ''
			      enqueue <abuf> for reconciliation
			      return quickly
			  ```
			- Then perform the actual read/diff/buffer mutation from a scheduled Lua callback. Neovim's autocommand documentation warns that `FileChangedShell` has context restrictions—among other things, the target buffer is not necessarily the current `%` buffer, and buffer switching/deletion is constrained. [^104]
			- The same queue should also receive explicit plugin watcher events. This prevents two independent reconciliation paths—core timestamp checking and your fs watcher—from racing one another.
		- ### Compute a real three-way merge, not two pairwise diffs
			- Neovim has excellent two-way diff primitives but no built-in high-level “merge these three arbitrary text snapshots and return conflict objects” API comparable to Git's merge machinery.
			- A practical first implementation can call:
			- ```text
			  git merge-file
			  ```
			- or a library exposing Git's merge-file/xdl behavior, using temporary representations of:
			- ```text
			  ours
			  base
			  theirs
			  ```
			- `diff3` is also viable and mirrors TextMate's proven design. The important point is the three inputs, not which executable is used.
			- A more integrated implementation could use `vim.diff()` twice to identify edits relative to the common base and perform its own interval merge:
			- ```text
			  Δours   = diff(base, ours)
			  Δtheirs = diff(base, theirs)
			  ```
			- Disjoint intervals are safe to combine. Overlapping intervals require either content-aware reconciliation or a conflict.
			- That second design enables richer Neovim-native conflict objects but is substantially more work than invoking a tested merge implementation.
		- ### Apply only changed ranges with `nvim_buf_set_text`
			- For a successful merge, avoid `:edit`/full-buffer reload if possible. `nvim_buf_set_text()` can replace precise buffer regions while preserving the rest of the buffer structure. Neovim's buffer APIs expose `b:changedtick` specifically so callers can detect whether another change occurred between observing a buffer and sending an update. [^105]
			- The plugin should:
				- 1. snapshot `b:changedtick` with `ours`;
				- 2. compute the merge asynchronously if desired;
				- 3. immediately before applying it, compare the current `b:changedtick`;
				- 4. if the user typed meanwhile, discard the stale merge calculation and recompute against the new `ours`;
				- 5. apply merged hunks from bottom to top with `nvim_buf_set_text()` so earlier offsets do not invalidate later ranges.
			- This generation check is mandatory. Without it, “near-instant agent merging” merely moves the race from the filesystem to the Lua callback.
			- Cursor/view preservation should use each window's saved view or extmark-relative positions. Extmarks generally move with text edits, which is preferable to a wholesale buffer replacement.
		- ### Make the automatic merge a single undoable user action
			- A successful external merge should enter the undo tree as **one coherent external-change transaction**, not twenty tiny `nvim_buf_set_text()` calls.
			- Neovim/Vim's `:undojoin` can join a subsequent modification into the current undo block. A plugin can apply its first merge hunk as a fresh change and use `:undojoin` before subsequent hunks, with care not to join into an unrelated preceding user keystroke. The invariant should be:
			- ```text
			  user edit
			  [undo boundary]
			  external generation #42 merged
			  [undo boundary]
			  user resumes typing
			  ```
			- That produces the Zed-like property that an automatically incorporated external edit can be undone without discarding everything else. Zed's source/issue behavior is a useful design precedent: its clean external reload is applied as an undoable transaction rather than treated as an editor restart. [^19]
			- For twenty files changed in one agent burst, there is a harder problem: Neovim's undo histories are per-buffer. It has no native **workspace transaction** that says “undo this Claude turn across 17 buffers.” A plugin can record its own transaction identifier and offer `:ExternalChangesUndoBatch`, but it must explicitly coordinate per-buffer undo or restore recorded snapshots.
		- ### Resolve only overlapping conflicts
			- When the three-way merge succeeds except for two overlaps, the UI should not ask which entire document wins.
			- A good Neovim interaction would:
				- apply every non-conflicting external hunk immediately;
				- leave the buffer dirty;
				- create a conflict object for each overlapping range;
				- decorate those ranges with extmarks/virtual text;
				- offer mappings such as **ours**, **theirs**, **both**, **open 3-way diff**, and **ask agent**;
				- allow the user to continue editing unrelated parts of the file.
			- Existing plugins can supply parts of this UI. **Diffview.nvim** is useful for rich diff inspection; **git-conflict.nvim** and conflict-marker-oriented plugins provide per-conflict ours/theirs/both interactions. They are not, by themselves, filesystem-generation trackers or automatic last-saved-base mergers, so the missing core is still a small synchronization/merge engine rather than a configuration-only solution.
			- For a full three-pane inspection, create scratch buffers for:
			- ```text
			  BASE
			  OURS
			  THEIRS
			  ```
			- and use Neovim diff mode. That should be an escape hatch for genuine conflicts, not the normal path.
		- ### Debounce changes by generation and by batch
			- Agents frequently use sequences such as:
			- ```text
			  write temp
			  rename temp → target
			  formatter rewrites target
			  import sorter rewrites target
			  agent performs second edit
			  ```
			- The watcher may therefore emit several events for what the human perceives as one edit.
			- A robust plugin should debounce events for a short window—on the order of tens of milliseconds for local files—then use **content hashes** to decide whether the generation actually changed. The debounce should not be a fixed “wait 500 ms after every event” if the goal is Zed-like immediacy; it should instead delay just long enough to coalesce the atomic-write burst.
			- For a 20-file agent operation, maintain a workspace batch window as well:
			- ```text
			  generation batch #87
			    foo.md    disk hash …
			    a.py      disk hash …
			    b.py      disk hash …
			    …
			  ```
			- Clean buffers can update immediately. Dirty buffers can merge independently. A nonmodal notification such as:
			- ```text
			  Claude/external: 20 files changed · 18 incorporated · 2 conflicts
			  ```
			- is far better than twenty dialogs.
			- There is no need to know that the writer was Claude to get this behavior. If provenance is available—from an agent wrapper, RPC, or filesystem metadata—the plugin can label batches, but the merge algorithm should remain correct with an anonymous writer.
		- ### Protect against “disk changed while I was merging it”
			- Every reconciliation needs two independent generation checks:
			- ```text
			  buffer_generation = b:changedtick
			  disk_generation   = hash(file contents)
			  ```
			- Suppose the plugin reads disk state `T1`, computes for 30 ms, and Claude writes `T2` before the result is applied. If the plugin applies the `T1` merge and declares disk synchronized, it is already stale.
			- The sequence should instead be:
			- ```text
			  read T1
			  record hash(T1)
			  merge
			  re-stat/re-read or compare latest queued hash
			  if disk != T1:
			      discard/rebase calculation against newest disk state
			  if b:changedtick changed:
			      discard/rebase against newest buffer state
			  otherwise:
			      apply
			  ```
			- This is optimistic concurrency control. It is the same conceptual protection an editor needs when an AI call takes seconds while the human continues typing.
		- ### Do not automatically save the merged buffer
			- If external change `T` is merged into a dirty user buffer `O`, the resulting `M` should normally stay **dirty**.
			- Automatically writing `M` back to disk would create a feedback loop:
			- ```text
			  agent writes
			  Neovim merges
			  Neovim autosaves
			  agent watcher wakes
			  agent rereads or rewrites
			  Neovim watcher wakes
			  …
			  ```
			- It also steals ownership from the agent process during an active turn.
			- The cleaner invariant is:
			- ```text
			  disk = latest external generation
			  buffer = disk + user's unsaved overlay
			  modified = true
			  ```
			- When the person eventually saves, Neovim writes the fully reconciled buffer. If another disk generation arrived in the meantime, merge it first.
		- ### Let cooperative agents bypass the filesystem conflict path
			- The best future design would add a tiny Neovim RPC endpoint:
			- ```text
			  begin_external_edit(path, base_hash, transaction_id)
			  apply_text_edits(path, edits, base_hash, transaction_id)
			  end_external_edit(transaction_id)
			  ```
			- A Claude Code/Codex wrapper could call Neovim over its existing RPC socket instead of rewriting an open file. The editor would then have structured edits, provenance, a base version, a transaction ID, and a chance to rebase each patch against `b:changedtick`.
			- That would move the workflow from “filesystem synchronization” toward Continue/Zed-style editor-native agent editing. Neovim's existing API is capable of applying such edits; what it lacks is a standard convention that external coding agents use.
			- The key missing Neovim primitives today are therefore not file watchers. Neovim 0.12 now has those. What it lacks is:
				- a built-in arbitrary-text **three-way merge API** returning structured conflicts;
				- a built-in **external edit transaction** abstraction with base generation and provenance;
				- a first-class **workspace undo/checkpoint transaction** spanning buffers;
				- a standardized **per-hunk pending-review model**;
				- a protocol by which external CLI agents announce structured edits instead of replacing files;
				- a cross-platform watcher abstraction that exposes atomic pathname replacement as a stable high-level file-generation event.
			- For the described workflow, the closest attainable design today is consequently:
			- ```text
			  Neovim 0.12 autoread
			          +
			  directory fs_event / core change notifications
			          +
			  exact last-synchronized snapshot per buffer
			          +
			  3-way merge(base, dirty-buffer, latest-disk)
			          +
			  nvim_buf_set_text range application
			          +
			  one undo block per external generation
			          +
			  extmark/per-hunk UI only for true overlaps
			          +
			  batch coalescing for agent turns
			  ```
			- That design gives the desired common case: Claude or Codex edits a different paragraph or function, and the change simply appears in the dirty Neovim buffer without throwing away the user's text and without asking which whole file should win. Only a genuinely overlapping edit becomes a decision point. It is the generic filesystem equivalent of what agent-native editors are increasingly doing with structured edit provenance, and it is much closer to TextMate's three-way model than to Logseq's two-version choice.
	- ## Footnotes
		- [^1]: https://neovim.io/doc/user/editing
		- [^2]: https://github.com/neovim/neovim/releases?ref=linuxtldr.com
		- [^3]: https://lists.macromates.com/hyperkitty/list/textmate%40lists.macromates.com/thread/KZJVBI7ZOEAQM6CAKNO7KSOYLCEQPDH3/
		- [^4]: https://support.jetbrains.com/hc/en-us/articles/40161047870354-Cannot-disable-autosave-unsaved-editor-buffer-overwrites-external-changes-on-tab-or-IDE-close
		- [^5]: https://code.visualstudio.com/blogs/2026/11/18/copilot-harness
		- [^6]: https://kiro.dev/docs/privacy-and-security/
		- [^7]: https://zed.dev/docs/ai/parallel-agents
		- [^8]: https://code.visualstudio.com/docs/agents/run/agents-window
		- [^9]: https://github.com/microsoft/vscode-wiki/blob/main/File-Watcher-Issues.md
		- [^10]: https://code.visualstudio.com/docs/editing/codebasics
		- [^11]: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks
		- [^13]: https://code.visualstudio.com/docs/agents/run/review-code-edits
		- [^14]: https://forum.cursor.com/t/agent-file-edits-do-not-create-a-timeline-local-history-entry/160159
		- [^15]: https://prod.cursor.com/docs/release-notes/ide
		- [^16]: https://docs.windsurf.com/de/windsurf/cascade/hooks
		- [^17]: https://docs.windsurf.com/pt-BR/best-practices/use-cases
		- [^18]: https://github.com/zed-industries/zed/blob/main/crates/language/src/buffer.rs
		- [^19]: https://github.com/zed-industries/zed/issues/62372
		- [^20]: https://github.com/zed-industries/zed/issues/48697
		- [^21]: https://github.com/zed-industries/zed/issues/63174
		- [^22]: https://zed.dev/docs/ai/agent-panel?highlight=markdown
		- [^23]: https://zed.dev/releases/stable
		- [^24]: https://www.jetbrains.com/help/idea/system-settings.html
		- [^25]: https://www.jetbrains.com/help/idea/saving-and-reverting-changes.html
		- [^26]: https://www.jetbrains.com/help/webstorm/file-cache-conflict.html
		- [^28]: https://youtrack.jetbrains.com/issue/IJPL-258166
		- [^29]: https://blog.jetbrains.com/fleet/2025/12/the-future-of-fleet/
		- [^30]: https://www.sublimetext.com/download?RewriteStatus=1
		- [^31]: https://nova.app/releases/?source=techstories.org
		- [^32]: https://help.nova.app/settings/files/
		- [^33]: https://www.reddit.com/r/PanicNova/comments/1pjwuul/this_document_has_been_modified_externally_how_to/
		- [^34]: https://help.nova.app/editor/comparison-view/
		- [^35]: https://public-library.tuskr.net/media/6d/BBEdit_10_User_Manual.pdf#page=198
		- [^37]: https://macromates.com/manual/en/commands
		- [^38]: https://macromates.com/manual/en/saving_files
		- [^39]: https://docs.kde.org/trunk_kf6/en/kate/kate/kate.pdf#page=97
		- [^40]: https://discuss.kde.org/t/kate-seems-to-have-lost-the-auto-reload-function-or-is-it-something-i-did/38642
		- [^41]: https://docs.kde.org/stable_kf6/en/kate/katepart/config-dialog.html
		- [^43]: https://www.gnu.org/software/emacs/manual/pdf/emacs.pdf#page=196
		- [^44]: https://ftp.gnu.org/old-gnu/Manuals/emacs/html_node/emacs_123.html
		- [^46]: https://vimhelp.org/editing.txt.html
		- [^47]: https://vimhelp.org/eval.txt.html
		- [^48]: https://neovim.io/doc/user/options/
		- [^49]: https://neovim.io/doc/user/vvars/
		- [^50]: https://docs.helix-editor.com/commands.html?highlight=changes+file
		- [^51]: https://docs.helix-editor.com/editor.html?highlight=auto+save
		- [^52]: https://github.com/helix-editor/helix/discussions/8468
		- [^53]: https://github.com/mawww/kakoune/blob/master/doc/pages/options.asciidoc
		- [^54]: https://github.com/lapce/lapce/blob/master/CHANGELOG.md
		- [^55]: https://github.com/notepad-plus-plus/npp-usermanual/blob/master/content/docs/preferences.md
		- [^57]: https://forum.obsidian.md/t/monitoring-for-external-changes/51660
		- [^58]: https://forum.obsidian.md/t/background-syncing-from-remote-vault/121746/2
		- [^59]: https://github.com/logseq/logseq/issues/6563
		- [^60]: https://docs.typora.io/guide/files-and-folders
		- [^61]: https://support.typora.io/Auto-Save/
		- [^62]: https://github.com/typora/typora-issues/issues/6525
		- [^63]: https://github.com/typora/typora-issues/issues/6560
		- [^64]: https://ia.net/writer/support/help/version-history
		- [^65]: https://ia.net/writer/support/basics/settings?tab=settings-mac
		- [^66]: https://www.zettlr.com/changelog
		- [^67]: https://forum.zettlr.com/d/76-undo-to-revert-changes-of-when-a-file-was-loaded-after-external-changes
		- [^68]: https://github.com/marktext/marktext/issues/2010
		- [^69]: https://github.com/marktext/marktext/blob/develop/packages/website/content/docs/end-user/PREFERENCES.md
		- [^70]: https://github.com/marktext/marktext/issues/5902
		- [^71]: https://foambubble.github.io/foam-template/docs/getting-started/get-started-with-vscode.html
		- [^72]: https://github.com/dendronhq/dendron
		- [^73]: https://docs.dendron.so/notes/7oCz8CUItnr00KB3MjnJ9/
		- [^74]: https://joplinapp.org/help/apps/external_text_editor/
		- [^75]: https://discourse.joplinapp.org/t/error-when-trying-to-use-an-external-editor/30159
		- [^76]: https://discourse.joplinapp.org/t/lost-data-during-external-editing-do-you-know-why-and-how-to-avoid-this/37554
		- [^77]: https://bear.app/faq/where-are-bears-notes-located/
		- [^78]: https://help.ulysses.app/the-library/external-folders
		- [^79]: https://stories.ulysses.app/open-files-a-simpler-way-to-edit-text-files-with-ulysses/
		- [^83]: https://forum.cursor.com/t/cursor-keeps-forcing-auto-accept-when-in-agent-mode/157627
		- [^84]: https://forum.cursor.com/t/agent-edits-made-via-the-terminal-script-shell-writes-dont-appear-in-the-inline-edit-review-ui/162348
		- [^86]: https://www.jetbrains.com/help/ai-assistant/junie-agent.html
		- [^87]: https://code.claude.com/docs/en/overview?_rsc=1w3nc
		- [^88]: https://github.com/anthropics/claude-code/issues/61794
		- [^89]: https://aider.chat/docs/git.html
		- [^90]: https://docs.cline.bot/core-workflows/task-management
		- [^91]: https://docs.continue.dev/ide-extensions/edit/quick-start
		- [^92]: https://docs.continue.dev/ide-extensions/agent/how-it-works
		- [^94]: https://kiro.dev/docs/extensions/vscode/using-kiro/
		- [^95]: https://voideditor.com/
		- [^96]: https://docs.continue.dev/ide-extensions/edit/how-it-works
		- [^104]: https://neovim.io/doc/user/autocmd/
		- [^105]: https://neovim.io/doc/user/api
