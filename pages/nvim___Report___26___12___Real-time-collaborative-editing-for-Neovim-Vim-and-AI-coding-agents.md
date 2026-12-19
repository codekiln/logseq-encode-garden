logseq-entity:: [[Logseq/Entity/ChatGPT/Deep-Research/Report]]
tags:: [[ChatGPT/Deep-Research]]
date-created:: [[2026-12-05 Sat]]
source:: https://chatgpt.com/c/6b1405dc-4dd4-83e9-9bbc-7ed037f0b3a0
see-also:: [[Claude/Code]], [[Codex/CLI]], [[CRDT]], [[LazyVim]], [[LazyVim/Log/26/12/05-Sat]], [[LazyVim/Q/How-can-Neovim-show-outside-changes-to-a-file-as-they-happen-like-Logseq-VS-Code-JetBrains-and-Obsidian]], [[nvim]], [[Person/codekiln/GitHub/logseq-gardener]], [[Person/codekiln/GitHub/logseq-gardener/Q/Is-there-open-source-code-from-Teamtype-or-Zed-that-a-logseq-gardener-Neovim-collaborative-editing-plugin-could-reuse-and-do-their-licenses-allow-it]], [[vim]], [[Zed]]
- # Real-time collaborative editing for Neovim, Vim, and AI coding agents
	- **Research date: December 5, 2026.**
	- ## Executive assessment
		- The answer is **yes, but no existing Neovim solution yet combines all of the properties in your target workflow**: true concurrent multi-writer editing, CRDT-grade convergence, a normal LazyVim buffer, selective/local undo, remote cursors, ordinary Markdown files on disk, and Claude Code/Codex acting as first-class peers rather than independently rewriting those files.
		- The closest current systems fall into three distinct categories:
			- **Teamtype, formerly Ethersync**
				- What it really provides: Mature, editor-agnostic **Automerge CRDT** daemon, Neovim + VS Code clients, local files, cursor sharing, peer-to-peer transport
				- Fit for simultaneous human + AI editing: **Best existing architecture to build on.** Its editor protocol is usable by scripts/agents, but ordinary Claude/Codex filesystem rewrites are not themselves CRDT-aware. [^1]
			- **Nomad**
				- What it really provides: Active 2026 Neovim-native collaboration using custom CRDTs, live edits/cursors/selections
				- Fit for simultaneous human + AI editing: **Best Neovim-native CRDT project.** Today it is Neovim-only; human/machine and cross-editor participation are stated future goals. [^2]
			- **live-share.nvim**
				- What it really provides: Active, open, cross-editor protocol, but **central-host line-level last-write-wins**, explicitly not CRDT/OT
				- Fit for simultaneous human + AI editing: Fine for mostly nonoverlapping lines; unsuitable if you need guaranteed preservation of simultaneous edits to the same line. [^3]
			- **nvim-mcp / direct Neovim RPC**
				- What it really provides: Lets Claude Code, Codex and other MCP agents change the *actual live Neovim buffer* instead of a stale disk copy
				- Fit for simultaneous human + AI editing: Probably the easiest way to eliminate your immediate disk/buffer drift. It is serialized RPC, **not collaborative convergence**; stale whole-buffer changes can still overwrite intervening typing unless version checks and fine-grained patches are added. [^4]
			- **claudecode.nvim / Avante / CodeCompanion**
				- What it really provides: Agent/editor integration, diffs and edits, but fundamentally tool calls or review/apply workflows
				- Fit for simultaneous human + AI editing: Better integration than external file rewriting, but not a shared CRDT document.
			- **Zed**
				- What it really provides: Native real-time human multiplayer plus agents using the same collaboration infrastructure; good Vim mode
				- Fit for simultaneous human + AI editing: **Closest complete editor-level product to the desired experience**, if changing editors is acceptable. Zed explicitly says agents can be followed in real time using the same multiplayer infrastructure as human collaboration. [^5]
		- The gap therefore appears genuine: **I could not confirm a polished, maintained Neovim plugin as of December 5, 2026 in which Claude Code or Codex can join the same CRDT document as the person typing and perform arbitrary concurrent edits with actor-local undo.** Teamtype gives most of the distributed-text machinery; nvim-mcp gives the agent-to-live-buffer bridge; Nomad gives a modern Neovim-native CRDT implementation. Combining those ideas is very close to the project you describe. [^1]
	- ## Neovim and Vim collaborative-editing projects
		- ### Current and historically important projects
			- **Teamtype / Ethersync**
				- Algorithm / consistency: **Automerge CRDT**; editor-facing revisioned JSON-RPC; peer-to-peer replication
				- Status as of Dec. 5, 2026: **Maintained, but explicitly in maintenance phase.** ~1.9–2.0k stars and ~99 open issues in late Nov. 2026; latest surfaced release v0.9.3 Oct. 28, 2026, with v0.9.2 Jul. 8. Funding ended in late 2025. [^1]
				- Other clients / agents: Neovim, VS Code, and any client implementing its JSON-RPC editor protocol; therefore unusually amenable to a script/MCP/agent adapter. [^8]
				- Undo, cursors, disk: Live cursors; CRDT persisted to `.teamtype/doc`; watches disk; can reintegrate offline disk changes by diffing them into the CRDT. External edits and editor ownership have changed over releases, so version-specific behavior matters. [^9]
				- LazyVim: Yes in practical terms: the Neovim plugin is ordinary Lua and supports modern Neovim; no LazyVim-specific incompatibility surfaced.
			- **Nomad**
				- Algorithm / consistency: Custom CRDTs
				- Status as of Dec. 5, 2026: **Active.** 691 stars and 1 open issue in the current GitHub crawl; repo says current collaboration is Neovim and future aim includes other editors and “human and machine alike.” [^2]
				- Other clients / agents: Today: Neovim peers. Cross-editor/machine peers: roadmap, not a shipped claim.
				- Undo, cursors, disk: Live cursor positions, selections and text edits. Detailed selective-undo/disk semantics were not documented clearly enough in primary sources I found to make stronger claims. [^2]
				- LazyVim: Should be compatible as a normal Neovim plugin; I did not find a LazyVim-specific compatibility test.
			- **live-share.nvim**
				- Algorithm / consistency: **Host-authoritative line-level LWW**, monotonic sequence number; deliberately no CRDT/OT
				- Status as of Dec. 5, 2026: **Active.** 297 stars, 3 issues; last commit Nov. 8, 2026. [^3]
				- Other clients / agents: Open protocol; tested against the `open-pair` VS Code client in both host/guest directions. An agent could implement the protocol, but I found no ready Claude/Codex client. [^3]
				- Undo, cursors, disk: Remote cursors/selections. Nonoverlapping line edits converge; same-line concurrent edits are arrival-order LWW and one can silently disappear. Independent undo histories cannot provide CRDT-style per-author undo. Guest buffers can be virtual rather than ordinary local-file replicas. [^3]
				- LazyVim: README provides a `lazy.nvim` setup; therefore directly suitable for LazyVim packaging. [^13]
			- **instant.nvim**
				- Algorithm / consistency: Custom collaborative algorithm; I could not confirm that it is a recognized CRDT or OT family
				- Status as of Dec. 5, 2026: **Inactive.** Repository activity stopped around Dec. 31, 2022; roughly 1.4k stars in late-2026 indexing. [^14]
				- Other clients / agents: Its architecture uses a collaboration server and Neovim clients; I found no maintained general agent/client API.
				- Undo, cursors, disk: Advertises separate undo/redo per user, virtual cursors and multiple buffers. Session-sharing mode intentionally did not imply immediate disk writes; explicit save commands materialized buffers. [^14]
				- LazyVim: It is a standard Lua Neovim plugin and can be loaded by Lazy, but its age makes modern compatibility a maintenance risk.
			- **Tandem**
				- Algorithm / consistency: CRDT; built around Atom **Teletype's sequence CRDT**
				- Status as of Dec. 5, 2026: **Inactive.** About 700 stars; last substantial repository activity surfaced in 2023.
				- Other clients / agents: Designed cross-editor: Sublime Text 3 and Neovim, with unofficial Vim support. This was unusually forward-looking, but its Python/Node-era dependency stack is now old.
				- Undo, cursors, disk: Peer collaboration and remote editing; modern disk/undo behavior was not sufficiently documented to recommend it today.
				- LazyVim: Technically loadable, but not a sensible new LazyVim dependency.
			- **Floobits for Vim/Neovim**
				- Algorithm / consistency: Server-mediated collaboration; I did not find a primary source that establishes a specific OT/CRDT algorithm, so I would not label it one
				- Status as of Dec. 5, 2026: **Abandoned/inactive.** The Neovim repository was last updated in 2021; the wider ecosystem largely stopped around the same period.
				- Other clients / agents: Historically supported multiple editors and a web client.
				- Undo, cursors, disk: Older Vim integration depended on event-loop/workaround behavior such as remote expressions and frequent update hooks, an indication of how difficult this was before modern `nvim_buf_attach`.
				- LazyVim: Historical interest only.
			- **CoVim**
				- Algorithm / consistency: Algorithm could not be confirmed from surviving primary documentation
				- Status as of Dec. 5, 2026: **Archived Apr. 3, 2019.**
				- Other clients / agents: Primarily Vim clients.
				- Undo, cursors, disk: Multiple users and colored cursors, but pre-modern Neovim API design.
				- LazyVim: No.
			- **livecode.nvim**
				- Algorithm / consistency: **Operational transformation**
				- Status as of Dec. 5, 2026: Last activity surfaced Oct. 8, 2023; appears inactive
				- Other clients / agents: Neovim-focused
				- Undo, cursors, disk: Insufficient maintained documentation for modern agent/disk semantics
				- LazyVim: Historical / experimental
			- **Teletype for Atom**
				- Algorithm / consistency: A purpose-built **sequence CRDT**; the lower-level `teletype-crdt` was reusable by other clients
				- Status as of Dec. 5, 2026: **Abandoned because Atom was sunset.** Repositories were archived in Dec. 2022.
				- Other clients / agents: Atom was the main product; Tandem reused its underlying CRDT to support other editors.
				- Undo, cursors, disk: Mature presence/cursor and collaborative text concepts for its era; no contemporary Neovim integration.
				- LazyVim: Not applicable
			- **`crdt.nvim`**
				- Algorithm / consistency: —
				- Status as of Dec. 5, 2026: **Could not confirm a significant maintained project by exactly this name.** Searches instead lead to Nomad, Teamtype, prototypes, and older collaboration plugins.
				- Other clients / agents: —
				- Undo, cursors, disk: —
				- LazyVim: —
			- The especially important distinction is that **live-share.nvim explicitly rejects CRDT/OT as a design choice**. Its roadmap calls the LWW model deliberate and says CRDT/OT is not planned; the expected pattern is one active author or light turn-taking. That makes it less appropriate for an agent that may make a large edit while you continue writing, even if your changes are usually spatially distant. [^15]
			- Teamtype is architecturally much closer to the target. Its editor protocol is framed as a simple LSP-like JSON-RPC stream. An editor opens a document with its current content; both editor and daemon keep revision counters; local `edit` messages contain deltas against a known revision; daemon-originated edits carry the editor revision they are intended for; stale edits can therefore be ignored and refreshed instead of blindly applied. Positions in the protocol are Unicode-codepoint based rather than Neovim byte offsets. It also has cursor messages as a separate, ephemeral concern. [^8]
			- The Teamtype filesystem story is unusually instructive. It persists the CRDT, observes filesystem modifications, and, after periods when the daemon was not running, compares the current file with its previous CRDT state and imports the diff. Its documentation explicitly describes the files as the source of truth after restart. The changelog also records real-world fixes for filesystem semantics: external file creation/modification, disabling Neovim `autoread` where reloads could corrupt peer consistency, and a 100 ms delete/re-create debounce for operations such as `git checkout` that manifest as atomic replacement rather than an in-place write. [^9]
			- That history also exposes the core problem in your Claude/Codex workflow: **a CRDT does not magically make an arbitrary full-file rewrite safe**. If an agent read version *N* of a file and later atomically replaces the file while the collaborative document is already at *N+k*, the daemon must know that the rewrite was based on *N*. A raw filesystem write carries no such causal information. A watcher can compute a textual diff, but without a known base revision it cannot always distinguish “the agent intentionally deleted this text” from “the agent never saw text that another writer inserted.” Teamtype mitigates and sometimes sidesteps this with ownership, revisioning, and disk reconciliation, but the truly safe solution is for the agent itself to participate through a revision-aware editing protocol. [^8]
			- There are also two separate 2026 “open collaboration protocol” directions worth not conflating. Teamtype maintainers discussed generalizing their editor-side protocol into a broader **Collaboration Editor Protocol** for editors such as Neovim. Separately, a Zed discussion proposed opening Zed's collaboration wire model so other editors could interoperate. I found these as proposals/discussions, not a deployed standard that a Neovim plugin can rely on today.
		- ### What happened to older attempts
			- The older projects mostly failed for ecosystem rather than theoretical reasons. Teletype lost its host when Atom was discontinued; Tandem inherited that era's dependencies; Floobits had to work around Vim's comparatively weak asynchronous buffer-notification model; and CoVim predates the Neovim APIs that now make granular text observation straightforward.
			- Xi Editor is the more interesting architectural warning. Xi deliberately explored a CRDT-backed, asynchronous multi-process editor where plugins could modify a replicated document, but Raph Levien's retrospective says transformations such as auto-indentation do not naturally fit the model when components can diverge and later reconnect; the RPC and plugin architecture accumulated substantial complexity. His conclusion was not that CRDT text editing is impossible, but that **making every editor subsystem behave like an independent replicated writer is a much harder problem than merely merging keystrokes**. [^17]
	- ## AI agents editing the live Neovim buffer
		- There is now a meaningful difference between “AI integrated with Neovim” and “AI edits Neovim's authoritative in-memory buffer.”
		- ### Direct RPC and MCP
			- Neovim's API is capable of the latter. A process can connect over Msgpack-RPC to a listening Neovim instance, read buffers, call `nvim_buf_set_text`, execute commands, subscribe to buffer changes, and leave saving under Neovim's control. The important primitive for a collaboration bridge is `nvim_buf_attach`: it gives an external/plugin client granular buffer-change notifications rather than requiring polling or file watching. Neovim also exposes a monotonically changing buffer `changedtick`, which is useful as an optimistic-concurrency token. Extmarks can track logical positions and ranges through edits and can render remote selections/cursors. [^18]
			- **nvim-mcp** demonstrates the practical agent-facing version of this architecture. Its MCP server connects to the running editor over Msgpack-RPC without requiring an in-editor plugin; its documentation explicitly lists Claude Code, Codex and OpenCode, says edits happen **in memory**, and says Neovim's undo history is preserved until the user saves. [^4]
			- For your immediate problem, that is a major improvement over ordinary agent file writes: if Claude and Codex are instructed to use nvim-mcp buffer operations for files that are currently open, both they and you are touching the same authoritative text.
			- It is not, however, equivalent to CRDT editing. An RPC server serializes operations through Neovim; it does not by itself make a stale operation semantically safe. Consider:
			- ```text
			  t0  Agent reads buffer revision 120.
			  t1  You insert a paragraph; changedtick becomes 127.
			  t2  Agent computes a replacement from its revision-120 snapshot.
			  t3  Agent sends "replace whole buffer with X".
			  ```
			- If the MCP implementation accepts step `t3` blindly, your paragraph can disappear. The safer API is a compare-and-swap or revisioned-patch model:
			- ```text
			  read(uri) -> { text, revision: 120 }
			  apply_edits(
			      uri,
			      base_revision = 120,
			      [
			          replace(range_a, "..."),
			          insert(anchor_b, "...")
			      ]
			  )
			  ```
			- If the current revision is 127, the server either rebases the patch through intervening changes or rejects it and asks the agent to reread. This is an inference from Neovim's revision/change APIs rather than a guarantee supplied by plain `nvim_buf_set_text`. [^18]
			- That yields a useful taxonomy:
			- **True collaboration** means independent writers can generate edits concurrently from divergent states and later converge. **Revision-aware RPC** means there is one authoritative buffer and tool calls are serialized, with stale operations rejected or rebased. **Plain RPC** merely serializes whatever mutations arrive. **Diff/review integrations** defer edits until a human accepts them. **Filesystem agents** write another representation entirely and depend on reload/reconciliation.
			- For your workflow, revision-aware RPC is probably enough for a surprisingly large fraction of the benefit because you said edits are generally far apart: there is no need for offline multi-master replication merely to avoid Neovim-versus-disk drift. CRDT becomes valuable if several agents really need to calculate and submit changes concurrently from older snapshots, or if multiple editor processes/machines should be writable replicas.
		- ### Claude Code IDE integration
			- `claudecode.nvim` is an impressive but different integration. It implements Claude Code's IDE-facing protocol through a WebSocket/MCP-style bridge and exposes editor state such as opened files, selections, diagnostics and diff views. Its source uses `nvim_buf_attach` in parts of its selection-tracking machinery, demonstrating fairly deep Neovim integration. [^21]
			- The important limitation for this question is the write path: its diff acceptance flow has historically signaled Claude Code to perform the underlying file modification and then synchronized/reloaded the affected buffers. That is much better than an unaffiliated terminal process because the plugin can protect unsaved state and coordinate review, but it is **not a CRDT peer continuously inserting into the same buffer while you type**. The design center is IDE context plus diff adoption rather than multi-writer document replication.
			- The useful opportunity is that Claude Code can already discover editor integrations and MCP tools. A Rust collaboration daemon could therefore expose a purpose-built MCP server—`read_live_document`, `apply_edits`, `subscribe_document`, perhaps `create_anchor`—and instruct Claude Code to use those tools rather than ordinary filesystem mutation. `claudecode.nvim` could remain responsible for terminal/UI/context while the collaboration daemon owns edits.
		- ### Avante, CodeCompanion and similar plugins
			- Avante and CodeCompanion are better characterized as **agentic editor plugins**, not shared-document systems. They can put model-generated changes into a buffer, expose tools, generate diffs and let the user apply or revert changes. Their advantage over an external `sed`/write-file agent is that the editor is aware of the operation. Their limitation is that the generation generally originates from a captured context or snapshot and is eventually applied as a discrete tool result; neither project advertises a distributed convergence protocol for simultaneous human/model insertion.
			- That distinction matters more than whether a plugin literally calls `nvim_buf_set_text`. A plugin can call `nvim_buf_set_text` and still destroy typing if it replaces a range derived from a stale snapshot. Conversely, a non-CRDT plugin can be safe for concurrent typing if it uses small patches plus a captured `changedtick`, refuses stale patches, and recomputes them against the new document.
			- A particularly useful pattern appears in newer Neovim MCP tooling that treats an edit as a short-lived capability: prepare or preview an edit against a known state, then apply it only if it has not become stale. For agent coding, this optimistic-concurrency approach is substantially simpler than making the LLM itself understand CRDT operations.
	- ## Vim-style editors designed for collaboration
		- ### Zed
			- Zed is the standout answer if the question is broadened from “Neovim plugin” to “Vim-like editor that already treats people and agents as collaborative participants.”
			- Zed's current documentation says multiple people can edit a shared project simultaneously and see each other's cursors and edits in real time. Its AI product documentation goes further: an agent can be followed while navigating/editing and uses “the same multiplayer infrastructure” as human collaboration; Zed explicitly names Claude Agent, Codex and OpenCode through ACP. [^5]
			- Its Vim mode is substantial rather than a token keybinding layer, but it should not be confused with embedding Neovim. Zed documents differences in Ex commands, multiple-cursor/visual-block behavior and other edge cases. The implementation has used Neovim-backed tests for Vim behavior, which is a strong signal that compatibility is taken seriously, but 100% Vim equivalence is not claimed.
			- For ordinary Markdown, Zed operates on normal project files on disk; collaboration is attached to the project/editor model rather than requiring a special document format. The tradeoff is ecosystem lock-in at the collaboration layer: although a 2026 discussion proposed cross-editor interoperability for Zed collaboration, I could not confirm a production protocol allowing a Neovim process to join a Zed collaboration session as a peer.
			- For the experience you described—“I keep writing while an agent works somewhere else in the same document, and I can see its work arrive”—Zed is the clearest existing reference implementation and probably the most important UX system to study. [^22]
		- ### Helix
			- Helix is modal but not a Vim emulator; its editing model is more Kakoune-like, typically selecting first and then operating. I found **no built-in production collaborative editing feature as of December 2026**.
			- There have been experiments and discussions about connecting Helix to external collaboration systems. One 2025 experiment tried to use LSP-like document synchronization across editors including Helix and Neovim, but the author described it as buggy and eventually abandoned the approach because document synchronization, ordering and editor differences were harder than expected. A 2026 discussion also asked for Teamtype integration, but Helix's lack of a general plugin runtime makes this materially harder than adding a Lua plugin to Neovim.
			- The lesson is relevant to your idea: **LSP's `didOpen`/`didChange` machinery looks temptingly close to a collaboration protocol, but LSP assumes an editor-to-language-server document synchronization relationship, not independent concurrent writers.** Treating every editor as if it were an LSP client of a shared mutable document leaves undefined questions about ordering, ownership and rebasing.
		- ### Kakoune
			- Kakoune has an unusually relevant architecture even though it is not a CRDT editor. Its native client/server model allows multiple front ends attached to one Kakoune session to manipulate the same buffers simultaneously. This is logically closer to “Neovim RPC with one authoritative buffer” than to distributed CRDT replication.
			- That design is compelling for local agent collaboration: if the human and agents all manipulate one authoritative editor/server process, no merge algorithm is necessary between replicas because there are no text replicas. It does not by itself solve offline or multi-machine independent editing, but it illustrates that **a single shared buffer plus good RPC may be a better solution than a CRDT when all writers are local**.
			- Kakoune's modality is selection-first and Vim-inspired rather than Vim-compatible. It works with normal files, including Markdown.
		- ### Lapce
			- Lapce inherited some of Xi's Rust/editor lineage and offers modal editing, but I found no evidence that real-time collaborative editing had become a production feature by December 2026. Earlier maintainer discussions explicitly treated collaboration as something not imminently planned.
			- It therefore does not currently offer a meaningful advantage over Neovim for this particular requirement.
		- ### Xi Editor
			- Xi is discontinued, but its design work remains highly relevant. Xi's text architecture explored CRDTs not just for remote human collaboration but for **asynchronous editor components**: a plugin or process could operate on a document snapshot and merge its result later.
			- That sounds almost exactly like modern AI-agent editing. The retrospective is consequently worth taking seriously: Levien describes the multiplication of complexity around RPC, versioning and plugin transformations, and specifically notes that transformations such as autoindent do not fit cleanly when separate processes can diverge and later reconcile. [^17]
			- The transferable principle is to **keep the number of first-class replicated writers small**. Human keystrokes and agent text operations can be CRDT actors; syntax highlighting, formatting previews, diagnostics and most LSP computations should not become CRDT replicas. When a formatter or code action needs to write, convert its result into a revision-aware patch at the canonical document service.
	- ## CRDT libraries and protocols worth building on
		- There are now several credible Rust choices. None eliminates the disk-bridge problem automatically.
			- **Yjs / Yrs (`y-crdt`)**
				- Rust status: Excellent. Yrs is the Rust implementation and aims at Yjs binary-protocol compatibility. Current repo ~2.2k stars. [^23]
				- Text / cursor / undo fit: `YText`, transactions/origins, snapshots, sticky indexes, UndoManager and awareness are supported in Yrs. [^23]
				- Ecosystem advantage: Very large cross-language/web ecosystem; easiest path if browser/JS clients might eventually join.
				- Main concern for this project: Coordinate conversion and document model complexity; disk reconciliation remains your job.
			- **Automerge**
				- Rust status: Core implementation is Rust; actively maintained by multiple maintainers. Automerge 3 substantially reduced memory use. [^24]
				- Text / cursor / undo fit: Supports collaborative text and causal sync. Teamtype proves it works for editor/file collaboration.
				- Ecosystem advantage: Strong local-first semantics and persisted history; real production precedent in Teamtype.
				- Main concern for this project: The project's own README says the native Rust API is comparatively low-level/poorly documented. [^24]
			- **Loro**
				- Rust status: Rust-native with bindings
				- Text / cursor / undo fit: Text CRDT based on Fugue; automatic merging, delta updates, history/time travel and version-control-oriented features. [^25]
				- Ecosystem advantage: Particularly appealing if your broader Logseq-garden tool might want history/tree structures beyond plain text.
				- Main concern for this project: Smaller interoperability ecosystem than Yjs; you would design the editor protocol yourself.
			- **diamond-types**
				- Rust status: Rust-native
				- Text / cursor / undo fit: Extremely text-focused; optimized implementation of **Eg-walker**. [^26]
				- Ecosystem advantage: Attractive performance profile and intellectually clean fit to plain text.
				- Main concern for this project: Less mature/stable application ecosystem and persistence/API guarantees than Yjs/Automerge.
			- **Eg-walker**
				- Rust status: Reference algorithm plus optimized diamond-types implementation
				- Text / cursor / undo fit: Specifically designed for collaborative text; EuroSys 2025 paper. [^26]
				- Ecosystem advantage: Modern research and strong text-editing focus.
				- Main concern for this project: Algorithm/library, not an editor/session/disk protocol.
			- **Teamtype editor protocol**
				- Rust status: Rust daemon, language-independent JSON-RPC clients
				- Text / cursor / undo fit: Revisioned text deltas + cursors
				- Ecosystem advantage: Most directly reusable protocol for “different editors connect to one collaborative document service.” [^8]
				- Main concern for this project: Some semantics are Teamtype-specific; not a broad standard.
			- **live-share.nvim protocol**
				- Rust status: Lua implementation, language-independent protocol
				- Text / cursor / undo fit: Patch + cursor protocol, but line-level LWW rather than CRDT
				- Ecosystem advantage: Very easy to implement; already cross-editor with `open-pair`.
				- Main concern for this project: Deliberately cannot preserve simultaneous same-line edits. [^3]
		- ### Yjs / Yrs
			- Yrs is especially attractive if interoperability matters. Its project explicitly aims for behavioral and binary compatibility with Yjs, and its feature table includes text insertion/deletion, transaction origins, snapshots, sticky indexes, UndoManager, awareness, and WebSocket/WebRTC-oriented provider support. [^23]
			- Those primitives map well to an editor:
				- transaction origin → “human in Neovim,” “Claude agent A,” “Codex agent B,” “filesystem importer”;
				- sticky/relative positions → durable cursor and selection anchors;
				- UndoManager → undo only transactions whose origin belongs to a particular local actor;
				- awareness → ephemeral remote cursor/presence;
				- update protocol → other editors/web applications later.
			- Its biggest practical trap is **indexing semantics**. Neovim's buffer text APIs use row plus byte-oriented columns in key places; JavaScript Yjs APIs traditionally expose UTF-16-centric string offsets; other protocols use Unicode scalar values. Emoji, combining marks and astral characters will expose any sloppy conversion immediately. The collaboration layer therefore needs one explicit coordinate system and thoroughly tested conversions rather than passing “character offsets” around ambiguously.
		- ### Automerge
			- Automerge is the conservative choice because Teamtype has already demonstrated the exact broad architecture: Automerge document, Rust daemon, persisted local state, editor adapters, remote cursors and real files. The Automerge project is actively maintained and says its Rust core is the implementation underlying the other language bindings. [^24]
			- The caveat is developer ergonomics: Automerge's own README says its Rust API remains relatively low-level and not well documented. [^24]
			- If the goal is to contribute to or reuse Teamtype's design, Automerge is the obvious choice. If the collaboration feature will live deeply inside your own Rust application and you value a text-specific API, Yrs, Loro or diamond-types may be easier to shape.
		- ### Loro
			- Loro is compelling for a Logseq-garden-oriented system because it is not limited to text: it supports collaborative text, maps, lists and trees, along with historical/version-control functionality. Its text implementation is based on Fugue and its documented feature set includes peer-to-peer synchronization, automatic merging, delta updates and time travel. [^25]
			- That could eventually let a system represent not only a Markdown buffer but garden-level operations—renames, page metadata, perhaps graph structure—inside one causal model. The downside is that you would be inventing more editor interoperability yourself than with Yjs.
		- ### Diamond-types and Eg-walker
			- Eg-walker is one of the most interesting post-2024 developments. The algorithm was published at EuroSys 2025; the authors identify diamond-types as their optimized Rust implementation. Their benchmark suite directly compares it against Yjs/Yrs, Automerge and OT implementations. [^26]
			- For a pure Markdown/plain-text service where history size and merge performance dominate, this is worth prototyping. For a first production version, though, the weaker surrounding ecosystem—presence, standardized network providers, selective-undo examples, editor adapters—means more application-layer work.
		- ### The unsolved part: CRDT ↔ ordinary file
			- Every candidate has the same fundamental boundary problem:
			- ```text
			  CRDT history:
			      A --- human inserts paragraph ---- C
			       \
			        \--- agent's stale snapshot ---- B
			  filesystem write gives you only:
			      bytes(B)
			  ```
			- The filesystem does not tell you “these bytes are an edit derived from state A.” It only tells you that a path now contains `B`.
			- A naive bridge computes:
			- ```text
			  diff(current_CRDT_text_C, disk_B)
			  ```
			- and imports that diff. This is wrong: because `B` never contained the human's paragraph, the diff may interpret that paragraph as an intentional deletion.
			- A causally correct bridge needs the **base state that the external writer saw**:
			- ```text
			  S = last snapshot known to external writer
			  D = bytes written by external writer
			  patch = diff(S, D)
			  apply patch causally at version(S)
			  merge patch with concurrent CRDT changes
			  ```
			- If you do not know `S`, you cannot always recover intent.
			- Teamtype's offline design works because it controls enough of the lifecycle to know what its persisted CRDT and files looked like when the daemon stopped, then imports the subsequent filesystem delta on restart. Its docs explicitly describe this comparison-and-import behavior. [^28]
			- For Claude/Codex, therefore, the best solution is not an ever-more-clever filesystem watcher. It is to **stop making the filesystem the agent protocol**.
	- ## Design for a Rust-backed Neovim collaborative buffer
		- For your existing Rust tool and language server, I would build this as a document service adjacent to the LSP rather than treating LSP itself as the collaboration protocol.
		- ### Authority and data model
			- The Rust process owns one collaborative document per path:
			- ```text
			  Document {
			      uri
			      crdt
			      materialized_utf8_text
			      revision
			      last_materialized_disk_hash
			      last_materialized_disk_revision
			      actors {
			          nvim:<instance-id>
			          agent:claude:<session-id>
			          agent:codex:<session-id>
			          filesystem
			      }
			  }
			  ```
			- The CRDT process is the **causal authority**. Neovim is the interactive materialization. Disk is a durable interoperability format. Agents are clients.
			- Do not make Neovim's buffer, the CRDT and the file three equal sources of truth. That creates three-way races. Instead:
			- ```text
			                   ┌──────── Claude MCP client
			                   │
			  Neovim ⇄ Rust collaborative document ⇄ Codex MCP client
			                   │
			                   └──────── disk materializer / watcher
			  ```
			- If the existing LSP process already has the relevant per-workspace lifetime and file-indexing infrastructure, reusing the process is reasonable, but I would put collaboration over a separate JSON-RPC/Msgpack/Unix-socket transport or custom channel. Standard LSP document synchronization is not designed to establish multi-writer causal semantics.
		- ### Neovim → CRDT
			- Attach to every collaborative buffer with `nvim_buf_attach(..., { on_bytes =... })`. The callback gives granular information about edits rather than a whole-buffer snapshot. Because Neovim invokes buffer callbacks under editing constraints, keep the callback minimal and schedule any buffer-mutating response outside it. [^18]
			- Conceptually:
			- ```lua
			  vim.api.nvim_buf_attach(buf, false, {
			    on_bytes = function(
			      _, buf, changedtick,
			      start_row, start_col, start_byte,
			      old_end_row, old_end_col, old_end_byte_len,
			      new_end_row, new_end_col, new_end_byte_len
			    )
			      enqueue_local_change(buf, changedtick,...)
			    end
			  })
			  ```
			- The queued handler reads exactly the inserted bytes, converts the byte-position range to the CRDT's coordinate model, and creates a transaction tagged with this Neovim actor.
			- The daemon acknowledges:
			- ```text
			  local_edit {
			      document
			      client_revision
			      changedtick
			      deletion
			      insertion
			  }
			  →
			  ack {
			      document_revision
			  }
			  ```
			- This is closely analogous to Teamtype's editor/daemon revision model, which is good prior art rather than something to invent from scratch. [^8]
		- ### CRDT → Neovim
			- When a remote operation merges, the daemon should send the **smallest materialized text patches** needed to make Neovim equal the new CRDT state:
			- ```text
			  remote_patch {
			      from_revision
			      to_revision
			      edits[]
			  }
			  ```
			- The Lua side schedules calls to `nvim_buf_set_text`.
			- Before applying, check that the plugin's expected buffer generation still matches. If local keystrokes have occurred since the daemon created the materialized patch, do not apply stale absolute ranges. Either:
				- 1. let the daemon merge the newly arrived local operations first and send a fresh patch; or
				- 2. send stable CRDT anchors in addition to text coordinates and resolve them at apply time.
			- The first approach is simpler.
			- You also need **echo suppression**:
			- ```text
			  daemon sends op X
			      ↓
			  Lua applies set_text(X)
			      ↓
			  on_bytes fires
			      ↓
			  Lua must not send X back as a new local operation
			  ```
			- A per-buffer “remote application” token or expected edit signature is sufficient. Teamtype's protocol documentation explicitly requires editor clients to avoid reflecting daemon edits back as new edits, which confirms this is a real rather than theoretical concern. [^8]
		- ### Remote cursors and selections
			- Do not store a remote cursor merely as `(row, column)`. Store its **CRDT-relative position**.
			- For example with Yrs:
			- ```text
			  remote cursor:
			      { actor, sticky_index / relative_position }
			  ```
			- At display time, resolve it to the current text coordinate and set one or more Neovim extmarks. Extmarks are an excellent rendering primitive because they track edits and support ranges, including multiline ranges; they should not be your distributed cursor identity because their meaning exists only inside one Neovim buffer. [^30]
			- Loro has analogous cursor/history concepts; Teamtype keeps cursor messages ephemeral rather than storing them permanently in the CRDT, which is also a sensible choice. [^9]
		- ### Undo
			- Undo is likely the hardest part to make feel native.
			- If every remote patch is simply injected with `nvim_buf_set_text`, Neovim sees one linear history of local and remote changes. Then the user's `u` may undo a collaborator's change rather than their own last action. `:undojoin` does not solve that; joining remote operations into the user's current undo unit is often worse.
			- There are three plausible strategies:
			- **Native-but-imperfect.** Give each inbound remote transaction its own undo block. Easy, but `u` traverses global editor history rather than author-local history.
			- **CRDT-owned selective undo.** In collaboration mode, remap `u` and `<C-r>` to “undo/redo the most recent transaction from this actor,” using Yrs/Loro/your own inverse-op mechanism. Materialize the resulting CRDT delta into Neovim. This gives the semantics users expect from Google Docs-like collaboration but means Neovim's native undo tree is no longer authoritative.
			- **Hybrid.** Preserve native undo for short periods of purely local typing, but on a collaboration boundary synchronize it with the CRDT undo manager. This can feel excellent but is substantially more complex.
			- For a new system I would choose the second. Yrs explicitly supports transaction origins and an UndoManager, giving you a natural way to scope undo to one actor. [^23]
			- `instant.nvim` is useful precedent here because it explicitly advertised separate undo/redo per user rather than pretending the ordinary single-user undo stack was automatically sufficient. [^14]
		- ### Disk synchronization
			- Writing the current document to disk is the easy direction:
			- ```text
			  CRDT revision R
			  → materialize UTF-8 bytes
			  → temp file
			  → fsync as desired
			  → atomic rename
			  → remember {hash, R, file identity}
			  ```
			- The watcher then ignores events corresponding to the daemon's own write.
			- External change ingestion is harder. Handle at least:
				- in-place writes;
				- truncate-and-write;
				- temp-file + rename atomic saves;
				- delete/re-create sequences;
				- Git checkout/reset;
				- file rename;
				- line-ending changes;
				- symlinks;
				- encoding changes;
				- writes while Neovim has unsaved changes.
			- Teamtype's changelog shows why this deserves first-class engineering: it specifically added debounce logic for delete/re-create patterns and disabled Neovim automatic reload in cases where a disk reload would break collaborative consistency. [^9]
			- I would use this policy:
			- ```text
			  If event hash == last_self_written_hash:
			      ignore
			  Else if external writer supplied base_revision metadata:
			      diff(base_snapshot, new_disk_bytes)
			      apply as actor=external against base_revision
			  Else if document has not changed since last disk materialization:
			      diff(last_disk_snapshot, new_disk_bytes)
			      apply safely
			  Else:
			      classify as unversioned concurrent rewrite
			  ```
			- For the last case, **do not silently turn absence into deletion**. Compute a three-way merge:
			- ```text
			  base    = last text written/read by daemon
			  ours    = current CRDT materialization
			  theirs  = new file contents
			  ```
			- Nonoverlapping changes can be imported automatically. Destructive overlap should become an explicit conflict or separate branch. That is less magical than blindly diffing but much safer.
		- ### Agent protocol
			- The cleanest agent API is an MCP server implemented by the Rust process:
			- ```text
			  get_document(uri)
			  → {
			      text,
			      revision
			  }
			  apply_text_edits(
			      uri,
			      base_revision,
			      edits
			  )
			  → {
			      new_revision,
			      rebased_edits?
			  }
			  create_anchor(uri, revision, position)
			  → anchor
			  insert_at_anchor(uri, anchor, text)
			  subscribe_document(uri)
			  → stream of revisioned edits
			  save_document(uri)
			  ```
			- The critical rule is that `apply_text_edits` is **not** “here is a new complete file.” It is “here are mutations derived from revision R.”
			- For small agent edits, ranges are sufficient. For long-running agents, stable anchors are better:
			- ```text
			  replace_between(
			      start_anchor,
			      end_anchor,
			      replacement
			  )
			  ```
			- If the person inserts text elsewhere, the anchors survive. If the person edits inside the target region, the CRDT can merge the operations or the service can flag semantic overlap.
			- Claude Code and Codex should be told, through their project instructions, to use this MCP interface for collaborative files and to avoid their ordinary write-file tool for those paths. `nvim-mcp` already demonstrates that both Claude Code and Codex can be routed through an MCP service connected to Neovim, so this is an extension of a proven integration shape rather than a speculative agent capability. [^4]
			- I would also support a simple command-line client:
			- ```text
			  garden collab read note.md --json
			  garden collab patch note.md --base REVISION --edits edits.json
			  ```
			- That lets shell-based agents participate even when MCP is unavailable.
		- ### Why the LSP should not be the synchronization algorithm
			- Your existing language server is a natural host process, but I would avoid pretending that `textDocument/didChange` is enough.
			- LSP document versions are fundamentally about keeping a language server's shadow document aligned with an editor. They do not define:
				- two editors editing the same document concurrently;
				- causal ordering between writers;
				- actor-local undo;
				- offline replay;
				- cursor awareness;
				- independent replicas;
				- how a server edits a document while an editor is editing it.
			- You can reuse the connection or process, but define collaboration semantics explicitly. Teamtype's editor JSON-RPC protocol is a useful minimal template: open-with-content, editor revision, daemon revision, delta messages, cursors, and stale-message handling. [^8]
		- ### Coordinate and encoding contract
			- Define this before writing code.
			- Neovim APIs expose positions partly in rows and UTF-8 byte columns. Teamtype chooses Unicode codepoints. Yjs has historically exposed string indexing aligned with JavaScript's UTF-16 representation. Your CRDT library may expose yet another model.
			- A robust protocol might use:
			- ```text
			  wire range:
			      UTF-8 byte offsets into a versioned snapshot
			  ```
			- or:
			- ```text
			  wire range:
			      Unicode scalar offsets
			  ```
			- Either is workable if every request names its base revision. For Neovim, UTF-8 byte positions are convenient. For cross-editor interoperability, scalar or UTF-16 positions may be easier depending on clients.
			- Build property tests around at least:
			- ```text
			  ASCII
			  é
			  e + combining acute
			  👨‍👩‍👧‍👦
			  emoji with skin tone modifier
			  CJK
			  CRLF
			  final line with and without newline
			  ```
			- A collaboration engine that works only on ASCII will fail in especially confusing ways because cursor positions and deletion ranges, not just displayed text, diverge.
		- ### Failure modes to design out
			- The dangerous cases are not the obvious “two people type the same character.” They are:
				- agent reads a stale full snapshot and returns a whole-file replacement;
				- filesystem editor uses atomic rename and watcher sees delete/create;
				- Neovim's `autoread` reloads a materialization behind your plugin;
				- a daemon-applied edit is reflected through `on_bytes` and re-imported;
				- an RPC patch uses stale absolute positions after local typing;
				- a formatter returns a WorkspaceEdit based on an old document version;
				- user invokes native undo and unexpectedly removes someone else's text;
				- two CRDT actors both rename/delete the same file;
				- a crash occurs after CRDT commit but before disk materialization;
				- a crash occurs after disk rename but before revision bookkeeping;
				- an agent generates a 5,000-line replacement for a 10-character semantic change;
				- git checkout changes 200 files while buffers remain open.
			- Teamtype's evolution demonstrates that file watching, `autoread`, editor revisioning and Git's write patterns are all production issues rather than edge-case speculation. [^9]
		- ### A pragmatic implementation path
			- A full CRDT is probably **not necessary for the first useful version**.
			- A strong first architecture would be:
			- ```text
			  Phase A
			      Rust daemon is authoritative
			      Neovim on_bytes → revisioned daemon edits
			      daemon → nvim_buf_set_text
			      Claude/Codex MCP → revision-aware patches
			      filesystem is materialization only
			  ```
			- This already fixes your present drift: the human and agents edit one logical live buffer, stale agent patches can be rejected, and writing continues uninterrupted when edits are disjoint.
			- Then:
			- ```text
			  Phase B
			      stable anchors
			      remote cursors via extmarks
			      actor-local selective undo
			      multiple Neovim instances
			  ```
			- Only then:
			- ```text
			  Phase C
			      replace linear revision engine with Yrs / Automerge / Loro / diamond-types
			      peer-to-peer or offline replicas
			      cross-editor clients
			  ```
			- That ordering avoids Xi's architectural trap of forcing every subsystem into distributed semantics before the UX has proven that it needs them. [^17]
			- If you know from the outset that multiple machines and independent offline writers matter, skip directly to a CRDT. In that case I would shortlist **Yrs** and **Automerge** first: Yrs for ecosystem, cursor/undo primitives and future web interoperability; Automerge if Teamtype compatibility or reuse is attractive. Loro deserves a prototype if garden-level structured history is part of the longer-term product, and diamond-types/Eg-walker is the most interesting text-specific performance option. [^23]
	- ## Overall conclusion
		- There are two separate problems hidden in the current workflow:
		- ```text
		  Problem 1:
		      agent writes disk while Neovim owns an unsaved buffer
		  Problem 2:
		      independent writers need concurrent, causally mergeable edits
		  ```
		- **Problem 1 already has practical solutions.** Connecting Claude Code/Codex to the running Neovim instance through RPC/MCP and applying revision-aware buffer patches eliminates the disk-versus-buffer split. `nvim-mcp` is the clearest present-day proof that Claude Code and Codex can operate this way. [^4]
		- **Problem 2 has mature building blocks but no complete Neovim+agent product.** Teamtype demonstrates Automerge-backed, editor-agnostic local-file collaboration; Nomad demonstrates a modern Neovim-native CRDT; Yrs, Automerge, Loro and diamond-types offer credible Rust foundations. What is missing is an agent-facing client that treats Claude/Codex as actual revisioned collaborators and a carefully engineered bridge among CRDT state, Neovim's undo/buffer model and ordinary files. [^1]
		- For the exact combination of **Vim-style editing + real-time human collaboration + live agent edits**, Zed is currently the strongest finished reference: it has real-time multiplayer, a serious Vim mode, and explicitly routes agents including Codex through the same multiplayer infrastructure used for people. [^5]
		- For staying in LazyVim, the most promising design is therefore **not another file watcher**. It is a small Rust collaborative-document service—potentially inside your existing language-server process—with Neovim attached through `on_bytes`, agents attached through revision-aware MCP/JSON-RPC, remote edits materialized with `nvim_buf_set_text`, remote locations represented by CRDT anchors and extmarks, selective undo owned by the collaboration layer, and disk treated as a durable projection rather than the coordination channel. That would fill a real gap that, as of December 5, 2026, I could not find already solved end-to-end.
	- ## Footnotes
		- [^1]: https://github.com/teamtype/teamtype
		- [^2]: https://github.com/nomad/nomad
		- [^3]: https://github.com/azratul/live-share.nvim
		- [^4]: https://github.com/paulburgess1357/nvim-mcp
		- [^5]: https://zed.dev/docs/collaboration/overview?highlight=sign+in
		- [^8]: https://teamtype.github.io/teamtype/editor-plugin-dev-guide
		- [^9]: https://github.com/teamtype/teamtype/blob/main/CHANGELOG.md
		- [^13]: https://github.com/azratul/live-share.nvim
		- [^14]: https://github.com/jbyuki/instant.nvim
		- [^15]: https://github.com/azratul/live-share.nvim/blob/main/ROADMAP.md
		- [^17]: https://raphlinus.github.io/xi/2020/06/27/xi-retrospective.html
		- [^18]: https://neovim.io/doc/user/api
		- [^21]: https://github.com/coder/claudecode.nvim
		- [^22]: https://zed.dev/ai?_f=uuaa
		- [^23]: https://github.com/y-crdt/y-crdt
		- [^24]: https://github.com/automerge/automerge
		- [^25]: https://github.com/loro-dev/loro/blob/main/README.md
		- [^26]: https://github.com/josephg/egwalker-paper
		- [^28]: https://teamtype.github.io/teamtype/offline-support.html
		- [^30]: https://neovim.io/doc/user/news-0.10/
