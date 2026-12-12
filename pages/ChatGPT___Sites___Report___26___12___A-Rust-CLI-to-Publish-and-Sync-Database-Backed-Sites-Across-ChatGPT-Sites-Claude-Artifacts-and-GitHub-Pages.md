author:: [[Anthropic/Model/Claude/5/2/Fable]]
date-created:: [[2026-12-12 Sat]]
see-also:: [[ChatGPT/Sites]], [[Claude/Artifact]], [[GitHub/Pages]], [[Rust]], [[ChatGPT/Sites/Q/Are there libraries or frameworks that let me build a static interactive site once and publish it to both ChatGPT Sites and Claude Artifacts?]], [[ChatGPT/Sites/Q/To what extent is it possible, either using Claude artifacts or using ChatGPT sites, to have a database that backs the site?]], [[ChatGPT/Sites/Q/Can-an-AI-add-items-to-the-Make-a-Book-Group-Site-without-clicking-through-the-page]]

- # A Rust CLI to publish and sync database-backed sites across ChatGPT Sites, Claude Artifacts and GitHub Pages
	- codekiln asked on 2026-12-12 what a dedicated, public, open-source [[Rust]] command-line tool could do for a site that is published to [[ChatGPT/Sites]], to a [[Claude/Artifact]] and to [[GitHub/Pages]] at once, when readers can write data on some of those copies. The goals: no host is special, git holds the data, rows written on one copy reach the others, and the tool copes with hosts that differ in storage, sign-in, comments and quotas. Security is a top concern, and codekiln wants to try a tool with as few dependencies as possible, zero if it can be done.
	- This report is a design proposal. On 2026-12-12 a throwaway prototype of its first slice was built and run against the working repository's history of pulls; the section What a prototype of the first slice showed has the results, and the sections below were changed where it showed a claim was wrong. Nothing past the first slice has been built. The report draws on a private work repository that has published several such sites since early December 2026, and on three earlier pages here: [[ChatGPT/Sites/Q/To what extent is it possible, either using Claude artifacts or using ChatGPT sites, to have a database that backs the site?]] for what storage each host documents, [[ChatGPT/Sites/Q/Are there libraries or frameworks that let me build a static interactive site once and publish it to both ChatGPT Sites and Claude Artifacts?]] for the page-side storage adapter, and [[ChatGPT/Sites/Q/Can-an-AI-add-items-to-the-Make-a-Book-Group-Site-without-clicking-through-the-page]] for how an AI writes to each host's store.
	- ## Recommendation
		- Build a small program, here called `sitesync` as a working name, with these commands: `check`, `plan`, `apply` and `pull`. Its core is written with the Rust standard library alone. It reads a manifest, compares git with each host, prints a plan, and merges rows that readers wrote on a host into files in git. It opens no network connection and holds no credential.
		- Each host gets an adapter: a separate program that the core starts and talks to in JSON lines over stdin and stdout, the way git talks to a [remote helper](https://git-scm.com/docs/gitremote-helpers). The adapter holds the host's credentials and whatever network code the host needs. The core treats everything an adapter returns as untrusted.
		- Data flows in one circle. A reader writes a row on a host. `pull` copies that row into git through a pull request. The site's build ships every row in git to every copy as a read-only snapshot. The tool never writes into a host's database, so two hosts never hold competing versions of one row and the tool needs no conflict resolution.
		- The first slice is `check` and the row merge, built with zero crates, fed from files, with no network at all. It is useful on its own because the merge is where a mistake loses or leaks reader data. A prototype built it that way and reproduced the working repository's merge on every real pull.
		- The largest risk sits outside the code: ChatGPT Sites and Claude Artifacts publish through tools inside an AI engine's session, and neither documents a scriptable interface a plain program can call. The adapter protocol contains that risk; it does not remove it.
	- ## What a prototype of the first slice showed
		- The prototype answered three questions: can the first slice be built with the Rust standard library alone, does it reproduce the working repository's merge script on real inputs, and does the core model fit the real data?
		- It was built with zero crates and `#![forbid(unsafe_code)]`. It opens no network connection, reads no environment variable and never reads the clock. `cargo tree` and `cargo metadata` list only the crate itself.
		- The raw files each pull read were not kept, so a script rebuilt each pull's input from the rows that pull committed and merged it into the file as it stood before the pull. It ran every pull through the existing merge script and through the prototype, and compared the rows after each one.
		- Results:
			- 27 host pulls in 6 sync commits across 3 sites: 27 produced the same rows in both, and none differed. 22 of them changed rows, and 5 changed nothing, which tested that a repeated pull adds nothing.
			- The same 27 pulls with messy and hostile rows added to every input (padding, unknown keys, emails in text and in author names, duplicates, rows with no id, cleared marks): 27 the same, none differed.
			- One more commit changed a synced file without a pull: a row written by hand in git. It is not counted as a pull.
			- 22 hostile-input tests pass, among them a row carrying a script tag, path traversal through collection, host and row names, 14 kinds of malformed JSON, an empty read of a `state` collection, rows that claim another host, and terminal escape sequences.
			- Two clean builds produced the same binary, and two replays printed the same output.
		- Measurements, on an Apple M2 Pro with Rust 1.100.1:
			- The JSON reader and writer: 335 lines, 317 without blank and comment lines.
			- The field-pattern matcher: about 330 lines.
			- All the source: 1,811 lines, plus 598 lines of tests.
			- A release build from an empty target folder: 1.6 seconds. The stripped binary: 579 KB.
		- Verdict: the first slice works with zero crates, and the merge rules held on every real pull. The model needed changes in eight places, each made in place below: the row file's format and order, a `git` origin for rows written by hand, a matcher for the regular expressions the real field rules use, declared field types, a wider definition of `state`, an explicit completeness flag, a removal guard that counts rows, and link targets named in the manifest.
		- Not done yet: the JSONTestSuite files and a fuzzer, and the choice between writing the current file format and changing the build.
	- ## The problem
		- A site of this kind has a page and data. Some data is authored: a person or a scheduled job puts it in git, and a build turns it into the page. Some data is written by readers on a live copy: a comment, a rating, a vote.
		- Authored data is easy. Git already holds it, and publishing is a one-way copy from git to each host.
		- Reader data is the hard part. Each host keeps it in its own store, with its own shape and its own idea of who the reader is:
			- A Claude artifact that declares a database keeps documents under paths, with access rules per path and the reader's Claude account as the identity. It also has comment threads of its own.
			- A ChatGPT Site keeps rows in [[Cloudflare/D1]], a SQL database, behind server code the site ships, with optional Sign in with ChatGPT. Uploaded files go to [[Cloudflare/R2]].
			- GitHub Pages serves files and stores nothing. A reader can only write through something else, such as a GitHub issue form.
		- So one site's state ends up in git plus one store per host, and no two of those stores can see each other. A host can lose its store, change its limits or close the product. Git is the one place the site's owner controls, can read offline, and can keep for years.
		- The tool's job follows from that: publish what git holds to every host, bring what readers wrote on each host back into git, and say plainly what each copy cannot do.
	- ## What the working repository taught
		- The private repository keeps each site in git and publishes it to all three hosts from one build. Its approach, in general terms:
			- One build writes a folder per host from the same page source and data.
			- The page reads and writes reader data through one small JavaScript interface with a backend per host. This is the storage adapter the earlier page on building once for both hosts proposed, now in use.
			- A file per site declares each collection of reader data: its fields, how each host stores it, and whether its rows may reach git. A second file says, per feature and per copy, whether readers can write there, are sent to an issue form, are sent to another copy, or cannot use the feature, with a reason for the last two. A check fails when a reason is missing.
			- A sync reads each host's new rows and merges them into JSON files in git through a pull request. The next build ships them, and each copy shows its own live rows beside the other copies' rows, labeled with the copy they came from.
			- A small file per copy, kept in git, records the copy's address and which commit it shows.
		- Those choices held up, and this design keeps them. The pain is elsewhere:
			- Publishing and reading need an AI engine's session. A task prints the tool calls and an agent performs them, so a publish or a sync is as reliable as the agent's reading of a page of steps.
			- The two AI hosts need two different agents, so one copy shows synced rows a day before the other.
			- The rules are spread over a Python build library, a JavaScript store, a merge script, task files and written steps for agents. A new rule touches several of them.
			- Reading a host is fragile in ways that can destroy data. For a collection where the host's read replaces what git holds, a failed read that returned an empty list would erase rows, and today a sentence in the agent's instructions is what prevents it.
			- Features and collections are declared in two files that mostly repeat each other.
			- Uploaded images are too large to pass through the same path as rows.
		- A dedicated tool can fix the middle of that list: one place for the rules, checked by a compiler, with the dangerous cases refused by code. It cannot fix the top of the list by itself, because that depends on what the hosts expose.
	- ## Invariants
		- These are the statements the tool must keep true. Each one is checkable.
			- Git holds the record. Every published file and every synced row can be rebuilt from a commit. Deleting a copy and running `apply` restores it, apart from rows the manifest keeps off git.
			- A host's store is an inbox. It is the authority only for rows written there that git has not yet copied.
			- Every row has one origin: a host and the row's id on that host, or `git` for a row a person wrote in git by hand. Only a pull from that host can add, change or remove a host's row, and only a commit can change a `git` row. The core stamps the origin itself, so an adapter for one host cannot write rows that claim another. The prototype found one site with a row written by hand in a collection readers also write, so the `git` origin is needed from the first slice.
			- Pulling twice adds nothing, and applying twice changes nothing.
			- Only what the manifest declares reaches git: declared collections, declared fields, within declared limits. A collection marked as staying on its host is never read.
			- Every collection states, for every copy, what a reader can do there. A missing answer is a compile-time impossibility in the tool and a `check` failure in the manifest.
			- The tool changes a host only by carrying out a plan that was printed first.
			- Rows from a host reach the default branch only through a branch that a person or a CI check has reviewed.
	- ## Core model
		- The nouns: a site, a copy (the site on one host), a collection, a row, and a record (the small file in git that says where a copy lives and what it shows).
		- One manifest per site declares all of it. The working repository's two files become one, because a feature and its collection were the same thing written twice; see [[My/Principle/Simplify/Not every distinction is worth recording]]. The prototype found that each feature names one collection on every site, so the merge holds. Three collections had no feature at all, two retired ones and one with no control on any copy, so the one manifest has to state what a reader can do with every collection on every copy, even when the answer is `none`.
		- ```json
		  {
		    "site": "reading-list",
		    "copies": ["claude", "chatgpt", "pages"],
		    "collections": {
		      "comments": {
		        "kind": "append",
		        "reach": "git",
		        "fields": {
		          "book": {"type": "id"},
		          "text": {"type": "text", "max": 2000}
		        },
		        "on": {
		          "claude": "write",
		          "chatgpt": "write",
		          "pages": {"form": "comment"}
		        }
		      },
		      "ratings": {
		        "kind": "state",
		        "reach": "git",
		        "fields": {
		          "book": {"type": "id"},
		          "stars": {"type": "int", "min": 1, "max": 5}
		        },
		        "on": {
		          "claude": "write",
		          "chatgpt": "write",
		          "pages": {"link": "chatgpt", "reason": "An issue form can add a row but cannot change one."}
		        }
		      },
		      "profiles": {
		        "kind": "state",
		        "reach": "host",
		        "fields": {"about": {"type": "text", "max": 500}},
		        "on": {
		          "claude": "write",
		          "chatgpt": {"link": "claude", "reason": "Profiles stay in each reader's own Claude record."},
		          "pages": {"link": "claude", "reason": "Profiles stay in each reader's own Claude record."}
		        }
		      }
		    }
		  }
		  ```
		- A collection has one of two kinds, and the kind is the only thing that changes how a pull is merged:
			- `append`: rows are added and stay, such as comments.
			- `state`: a set the host reads whole, so a pull replaces that host's rows. A reader's rating is one kind; a setting any reader changes for everyone, such as which parts of a site show, is another. The real `state` collections key rows by whatever the host keys them by, not always by reader and target, and some mark a row as taken back with a field instead of removing it.
		- A row in git keeps its origin host, its id there, the time the host recorded, the author as the host's opaque id with an optional display name, and the declared fields. Rows live in `data/<collection>.jsonl`, one row per line, sorted by host and id, so the same rows always produce the same file and a git diff shows one line per changed row.
		- That file is a change for the build. The working repository's build reads one JSON object per collection with the rows ordered by time and the time of the last sync, and its pages label another copy's rows with that sync time. With the new file, the build sorts by time itself and takes the sync time from the pull's commit. In 13 of 18 committed files the time order differs from the host-and-id order; the rows are the same.
		- Each field declares a type: text, an integer or true-or-false, with limits. The working repository declares none, and its merge script keeps any JSON value it is given, so a nested object where a number belongs would reach git unchecked. The declared types are stricter and changed nothing on the real history.
		- In Rust the manifest parses into types where the bad combinations cannot be written down, per [[My/Principle/Make Illegal States Unrepresentable]]:
		- ```rust
		  enum Access {
		      Write,
		      Form { template: Name },
		      Link { to: Host, reason: Reason },
		      None { reason: Reason },
		  }
		  enum Kind { Append, State }
		  enum Reach { Git, HostOnly }
		  ```
		- A link with no reason, a link to a copy that cannot write, a form on a `state` collection, or a field named like a key the merge stamps on every row (`id`, `host`, the author and time keys) fails when the manifest is parsed. No later code has to check for it.
		- A link names the copy it opens. The working repository's files only say `link`, and the page picks the copy at run time; naming it in the manifest lets `check` find a link to a copy that cannot write.
		- The manifest and the rows are JSON because JSON is the one format the hosts, the page and git tooling already share, and because a strict JSON reader is small enough to write and test by hand; see [[My/Principle/Simplify/Prefer Standards and Defaults]].
	- ## Host adapter protocol
		- An adapter is a program that answers these requests, one JSON object per line:
		- ```text
		  -> {"v":1,"op":"describe"}
		  <- {"ok":true,"publish":"files","stores":["documents","comments"],"limits":{"text_mb":20}}

		  -> {"v":1,"op":"status","record":{...}}
		  <- {"ok":true,"live":"<digest of the files the copy shows>"}

		  -> {"v":1,"op":"publish","dir":"<absolute path>","digest":"<digest>","record":{...}}
		  <- {"ok":true,"address":"https://...","host_id":"..."}

		  -> {"v":1,"op":"pull","collection":"comments","cursor":"<opaque>"}
		  <- {"row":{"id":"...","at":"2026-12-11T15:04:05Z","author":{"id":"...","name":"..."},"fields":{...}}}
		  <- {"ok":true,"cursor":"<opaque>","complete":true}
		  ```
		- `describe` says what the host can do, so `check` can fail a manifest that asks a files-only host to store ratings, and `plan` can warn when a snapshot is larger than the host's limit. This is how one interface covers hosts with different features: the host states its abilities, and the manifest states what each copy does about a missing one. [rclone](https://rclone.org/overview/#features) does the same with the feature list each of its backends reports.
		- `status` and `publish` cover the page. `pull` covers reader data. `complete` says whether the adapter returned every row the host holds; the core replaces a `state` collection's rows only when it is true. The rows files that agents save today are bare lists with nothing that says they are complete, so the prototype's file-fed `pull` refuses a `state` collection unless the file or a flag says the read was complete.
		- There is no request that writes a row into a host's store.
		- Everything specific to a host stays inside its adapter: how a Claude artifact keeps one document per reader that holds all that reader's ratings, how a ChatGPT Site exposes a table through its own server code, how a GitHub issue form's body turns into fields. The core sees rows.
		- The protocol is the tool's one interface to the outside, so it has to stay narrow and versioned; see [[My/Principle/Simplify/Create Uniform Interfaces]] and [[My/Principle/Simplify/Minimize Surface Area]]. A request the core does not know, or an answer with a key the protocol does not define, is an error.
	- ## Plan, apply and pull
		- ```mermaid
		  flowchart TB
		    G["Git: manifest, rows, records"]
		    B["The site's own build writes a folder per host"]
		    P["plan: the core compares each folder's digest with each copy's status"]
		    A["apply: the core carries out the saved plan"]
		    X["Host adapters: separate programs that hold the credentials"]
		    H["Claude artifact, ChatGPT Site, GitHub Pages"]
		    U["pull: an adapter returns the rows readers wrote"]
		    V["The core checks each row against the manifest and merges it"]
		    R["Branch and pull request with the new rows"]
		    G --> B --> P --> A --> X --> H
		    H --> U --> V --> R --> G
		  ```
		- `check` reads the manifest, the rows and the records, and fails on anything that breaks an invariant. It needs no adapter and no network, so it runs in a pre-commit hook and on a plane.
		- `plan` asks each adapter for its copy's status and writes a plan file: which copies would be published, from which digest to which, and which collections would be pulled. The plan is data. A person or a CI job can read it, diff it, and approve it. An exit code says whether the plan is empty.
		- `apply` takes a plan file and carries it out. It refuses when the checkout has changed since the plan was made, when the checkout has uncommitted changes, or when it is not on the default branch. After each publish it updates that copy's record. Each step is safe to repeat, so an `apply` that died halfway is finished by running `plan` and `apply` again.
		- `pull` reads reader rows from the hosts and merges them into `data/`. It refuses to run on the default branch, so the rows have to arrive through a branch and a pull request. All collections of a site from one pull land in one commit, so a reader of the history sees one sync as one change.
		- The site's own build stays outside the tool. `sitesync` publishes a folder that a build produced and promises one thing to that build: the format of the rows in `data/`.
		- Declaring the end state and letting the tool work out the steps follows [[My/Principle/Declarative over Imperative]]; printing the steps before taking them follows [[My/Principle/Explicit is better than Implicit]]. The shape is [terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan) and apply, with one difference that matters for security: Terraform's state file often holds secrets, and this tool's record has a fixed set of keys with no room for one.
	- ## Sync rules
		- Rows from every host reach every copy by one route: host, then git, then the next build's snapshot. A copy shows its own live rows plus the snapshot's rows from the other hosts, labeled with where they came from. A comment written on the ChatGPT Site appears on the Claude artifact and on Pages after the next pull and publish.
		- Because a row can only be changed on the host where it was written, two hosts never edit the same row, and the merge has no conflict to resolve. Kleppmann's *Designing Data-Intensive Applications* describes this as routing all writes for a record through one place, and calls avoiding conflicts the simplest way to deal with them.
		- The merge for one host and one collection:
			- `append`: add the rows git lacks, keyed by host and id. A row already in git is left alone.
			- `state`: when the adapter said its read was complete, replace that host's rows with the rows returned. Otherwise change nothing and say so.
			- A `state` pull that would remove more than half of a host's rows stops and asks for an explicit flag. This is the guard against a failed or hostile read that returns an empty list, and an empty read of a host that held rows always crosses it. In the real history the only removal took one of a host's two rows, which sits on the line: a share any lower would have stopped an ordinary pull. Small collections make a share coarse, so the guard should also count rows, for example by always allowing the removal of a single row.
		- One person who rates the same book on two hosts produces two rows, because the tool does not know the two accounts belong to one person. The page decides what to show; showing the newer one is last-writer-wins applied at display time, where a wrong guess costs nothing in git. One site already lets a reader record that two profiles are one person, as ordinary rows in a collection the page applies, so a site can join accounts without the tool knowing.
		- The cost of these rules: a copy shows another copy's rows only as of the last publish, and a reader cannot change on one copy what they wrote on another.
	- ## Threat model
		- The tool touches host credentials, reader data that ends up in a git repository, and published pages that run in visitors' browsers. The design treats the hosts, the adapters' output and the repository's own manifest as inputs that may be hostile.
		- ### Dependencies as an attack path
			- A crate that a build pulls in runs with the developer's rights at build time, through build scripts and procedural macros, and with the user's rights at run time. The core has no crates, so that path is closed for the part that reads and writes the git record.
			- Network code, and any crates it needs, lives in adapters. Each adapter is a separate decision to trust, visible in the user's configuration, and a flaw in one cannot reach another host's credentials.
		- ### Credentials
			- The core has no flag, environment variable or configuration key that takes a token, so it has nothing to leak into a log, a plan file or a commit.
			- An adapter gets its credentials from the tool the user already signed in with, such as `gh`'s keyring or an AI engine's connector.
			- The core starts each adapter with an empty environment plus the variable names the user's own configuration lists for that adapter.
			- The record and the plan have fixed keys. An adapter's answer with an unknown key is refused, so an adapter cannot place a token in a file that gets committed.
		- ### Which program runs
			- The repository's manifest names hosts. The user's configuration, outside the repository, maps each host name to the absolute path of an adapter. A pull request can therefore change what is published and can never choose which program runs on the machine that publishes it.
			- `plan` prints each adapter's path. The core starts programs with an argument list and no shell, and every name that becomes an argument or a path matches a short pattern of lowercase letters, digits, hyphens and underscores. Real collection names use underscores.
		- ### Content that comes back from a host
			- Anyone who can open a copy can write a row, so every row is hostile until checked. The JSON reader has limits on size, nesting depth and row count. The core keeps declared fields only, checks each against its type and length, and rejects control characters.
			- `plan` and `pull` print row text only after removing terminal escape sequences, so a comment cannot rewrite what the person approving a plan sees.
			- Rows stay data from end to end. In git they are lines of JSON. The build ships them as a separate JSON file, and the page inserts text as text. The writer also escapes `<`, `>`, `&` and the two Unicode line separators, so a row file pasted into a `<script>` element cannot close it. The prototype's tests include a row that carries a script tag and check that the file holds no raw angle bracket and gives the text back letter for letter; the check that the published page shows it as letters belongs to a later phase.
			- Uploaded files, when they arrive in a later phase, are accepted by the file's leading signature from a short list of image types, capped in size, and named by their hash. SVG is refused because it can carry script.
		- ### A host that turns hostile
			- A compromised host, or a compromised adapter, can return any rows it likes. It can affect only rows whose origin is that host, because the core stamps the origin and no declared field may share a name with an origin key. The working repository's merge script writes the declared fields after the origin keys, so a field named `host` would let a row overwrite its own origin; no site declares one, and the manifest parser refuses it.
			- Its rows arrive on a branch, pass `check` in CI, and are read in a pull request before they reach the default branch. The removal guard stops a mass deletion. Git history keeps whatever a bad pull changed, and reverting the merge commit undoes it.
		- ### Paths
			- An adapter never supplies a path. The core builds every path it writes from the site and collection names it has already validated, writes only under the site's `data/` folder, and refuses when any folder on the way is a symbolic link.
			- On publish, the core lists the build folder without following symbolic links, so a link in a build cannot send a private file to a host.
		- ### Personal data
			- The manifest's `reach` decides which collections may enter git at all, and that decision is hard to take back: a row removed in a later commit is still in the history. The documentation has to say so where a site owner chooses `reach`.
			- An author is stored as the host's opaque id and an optional display name. A display name or a text field that looks like an email address is dropped or masked before it is written, as the working repository does today.
	- ## Dependency budget
		- The Rust standard library covers reading arguments, files and folders, starting programs and talking to them through pipes, exit codes, and sorted maps. A program that parses a manifest, compares two sets of rows and writes files needs nothing else.
		- The standard library lacks these, and each one has an answer:
			- JSON. A strict reader and writer for the subset the tool uses took 335 lines in the prototype. It refuses duplicate keys, lone surrogates, fractions and nesting deeper than 32, and caps input at 16 MiB. It is the piece most exposed to hostile input, so it gets the heaviest testing: the [JSONTestSuite](https://github.com/nst/JSONTestSuite) files and a fuzzer run in CI. The prototype has not run either yet. Fuzzing tools are development tools and stay out of the shipped program.
			- Hashing. The core asks `git hash-object` for digests. Git is already required and already trusted with the repository.
			- Dates. The core keeps a host's timestamp as text after checking its shape, and never reads the clock, which also makes a plan reproducible.
			- TLS, HTTPS and OAuth. The core does none. This is the wall, and it is why the network sits in adapters.
			- TOML and YAML. The tool uses JSON.
			- Regular expressions. The real field rules use them, with groups, alternation and nested counted repetition, so the core needs a matcher. The prototype has one written by hand, about 330 lines, that compiles a pattern to a small state machine and runs every state at once. Its time grows with the length of the value, so a hostile value cannot make it run for minutes, and it refuses features outside its subset when the manifest is read. Declared types for the common shapes, such as a timestamp, a list of names or a reference to another row, would shrink what the matcher has to cover.
		- The options for where network code lives:
			- One binary that runs `git`, `curl` and `gh` itself. This keeps the crate count at zero and puts every host's details and every credential's path through one program. It also fails on the hosts that matter most here, because neither AI host offers an interface `curl` can call for publishing.
			- One binary with a small reviewed set of crates, such as rustls for TLS and a JSON crate. This is the easiest tool to install and use. rustls brings a cryptography library with C and assembly code and, with an HTTP client on top, dozens of crates to review and keep reviewing.
			- A standard-library core with adapters as separate programs. The core carries no network code and no credentials. The first-party GitHub Pages adapter can itself be standard-library Rust that runs `git` and `gh`. An adapter that has to speak HTTPS or an AI host's connector carries its own dependencies, reviewed on their own.
		- I recommend the third. [Terraform providers](https://developer.hashicorp.com/terraform/plugin/how-terraform-works) and [git-annex external special remotes](https://git-annex.branchable.com/design/external_special_remote_protocol/) both run as separate programs for the same reason: the set of hosts is open-ended and the core should not grow with it.
		- What it costs:
			- A person installs more than one program and writes a configuration file that names each adapter.
			- The project maintains its own JSON code and its own argument parsing, with plainer help text than a library would produce.
			- The protocol becomes a public contract that needs a version number and compatibility rules from the first release.
			- Zero crates in the core is not zero trust in the whole tool. The Rust compiler, the standard library, `git`, and each adapter remain trusted.
		- For whatever code remains, the hygiene is ordinary and should be enforced by CI:
			- `#![forbid(unsafe_code)]` in every crate, no build scripts and no procedural macros in the core.
			- A CI step that fails when the core's `cargo metadata` lists any package but itself.
			- A committed `Cargo.lock` and a pinned compiler version, with builds run using `--locked`.
			- For any adapter that has crates: [cargo vet](https://mozilla.github.io/cargo-vet/) for recorded reviews, [cargo deny](https://embarkstudios.github.io/cargo-deny/) for license and source rules, and [cargo audit](https://rustsec.org/) for known advisories.
			- Reproducible release builds, checked by building on two machines and comparing the results, with signed build attestations on each release.
			- CI workflows that run with read-only repository permissions and pin each action to a commit.
	- ## Patterns used, and where they come from
		- Ports and Adapters, from [[Person/Alistair-Cockburn]]'s Hexagonal Architecture. The core defines the port, which is the protocol, and each host plugs in from outside. This is the design's main structural choice.
		- Anti-Corruption Layer and Bounded Context, from Evans' *Domain-Driven Design*. Each host is its own context with its own words for a reader, a record and a permission. The adapter translates, so "document path", "D1 table" and "issue form" never appear in the core. Reader identity stays inside each context; the tool does not try to merge it.
		- Canonical Data Model, Message Translator and Idempotent Receiver, from Hohpe and Woolf's *Enterprise Integration Patterns*. The row is the one shared shape, each adapter translates its host's shape into it, and the merge keyed by host and id makes a repeated pull harmless.
		- Command, from [[Book/94/Design Patterns]]. A plan is a list of actions saved as data and carried out later, which is what lets a person read and approve it first.
		- Unit of Work, from Fowler's *Patterns of Enterprise Application Architecture*. One pull is one commit: all of a site's collections change together or none do.
		- Event log and derived data, from Kleppmann's *Designing Data-Intensive Applications*. Git history is the log of record, and each published copy is a view derived from it that can be thrown away and rebuilt. A pull with a cursor is a polling form of change data capture.
		- Deep modules, from [[Person/John Ousterhout/Book/18/A Philosophy of Software Design]], and [[My/Principle/Simplify/Fewer and Deeper]]. The core has few modules, each with a small interface over real work: the manifest module turns text into validated types, the merge module turns git's rows and a host's rows into new rows, the plan module turns records and statuses into actions, and the protocol module talks to adapters.
		- Patterns considered and left out:
			- Strategy. The two collection kinds are two arms of a `match`. A pluggable merge policy would invite kinds whose safety nobody has worked out.
			- Observer. Nothing watches a host. A scheduler outside the tool runs `pull`.
			- Memento. Git history already is the saved state.
			- CRDTs. An append collection keyed by host and id is already a grow-only set, the simplest CRDT, and needs no library. Anything richer needs merge code running inside every host on every write and one identity shared across hosts. Neither exists here.
	- ## Prior art
		- [git remote helpers](https://git-scm.com/docs/gitremote-helpers) and git-annex external special remotes are the model for the adapter: a named program, a line protocol over stdin and stdout, and a first request that lists capabilities.
		- Terraform is the model for `plan` and `apply`, and the caution about state files.
		- rclone shows one interface over stores with unequal features, by having each backend report what it supports.
		- [[dvc]] and git-annex keep large files outside git and commit a small pointer with a hash. Uploaded images should follow that route when they are added, as this garden already does for binary files.
		- [Litestream](https://litestream.io/) replicates a SQLite database continuously by reading its write-ahead log. It needs access to the database file, which no host here offers, so polling through the host's own read path is what remains.
		- [[Datasette]] and [[Person/Simon Willison]]'s [baked data](https://simonwillison.net/2021/Jul/28/baked-data/) pattern ship read-only data inside the deployed site. The snapshot of other hosts' rows is baked data. His [git scraping](https://simonwillison.net/2020/Oct/9/git-scraping/) pattern, a scheduled job that commits fetched data so history shows every change, is what `pull` does.
		- [[Dolt]] merges SQL tables cell by cell using primary keys. Rows in sorted JSON lines with a host-and-id key get the useful part of that from plain git, without a database program in the path.
		- [Automerge](https://automerge.org/) merges concurrent edits to one document. This design removes concurrent edits to one row, so it has nothing for Automerge to do.
		- The earlier report [[Task/Management/Git-Friendly/Report/26/CRDT vs SQLite in git for task management]] weighs the same choice between CRDT files and plain files in git for a different kind of data.
	- ## Out of scope
		- Building pages. The tool publishes a folder; any build system can make it.
		- Writing rows into a host's store. The one exception worth adding later is restoring a host's own rows from git after the host lost them.
		- Merging concurrent edits to one row, and matching one person's accounts across hosts. A site can still join accounts with ordinary rows that its page applies.
		- Managing who may open a copy. The working repository handles sharing with a separate, human-approved step, and sharing mistakes are costly enough to keep apart from publishing.
		- Running as a service, watching for changes, or pushing updates to open pages.
		- Holding credentials, opening network connections, or loading adapter code into its own process.
		- Database schema changes on a host. The site's own server code owns those.
	- ## Build order
		- Each phase ends with something a person can use and a test that says it is done.
		- ### Check and merge, with zero crates and no network
			- The manifest types, `check`, the JSON reader and writer, the pattern matcher, and the merge, run as `pull --from <host> <file>` on rows that some other process saved to a file.
			- This replaces the merge script in the working repository, in the manner of [[My/Principle/Follow Ratchet Migrations]]. The prototype showed that the rest cannot stay as it is: either the tool writes the current file format, sync time included, for one release, or the build learns to read the new row files in the same change. Done when both produce the same rows from the same inputs across the repository's history of pulls, and the hostile-input tests pass. The prototype met both on rows rebuilt from the history; the JSONTestSuite files and a fuzzer remain.
		- ### Protocol, plan and apply, with a GitHub Pages adapter
			- The adapter protocol, the records, `plan`, `apply`, and a Pages adapter that runs `git` and `gh`: publish by pushing the build, pull from issue forms. GitHub documents every interface this needs, and the whole loop runs in CI with no AI engine.
			- Still zero crates. Done when a new site goes from an empty folder to a published Pages copy with a comment form, and a second `plan` prints nothing.
		- ### Claude artifact adapter
			- Publish, status, and pull from the artifact's database and comments. The open question is transport: a program that speaks the artifacts connector's protocol directly, or one that hands a work order to an AI engine session and reads the result. A short spike decides.
		- ### ChatGPT Sites adapter
			- The same, with pull through a read endpoint in the site's own server code. The same transport question applies.
		- ### Files and restore
			- Uploaded images through hash-named files and pointers, and `restore` for a host that lost its own rows. One site already syncs images into git as files, so this phase has a real collection to test against.
	- ## Risks
		- The AI hosts may offer no path a program can use unattended. Today both publish through tools in an AI engine's session. If that stays true, their adapters are wrappers around an agent, and the tool's promise for those hosts shrinks to: the plan is exact, the merge is safe, and the agent has less to get wrong. This is the risk most likely to limit the tool's value, and the Pages-first order is there so the core proves itself before meeting it.
		- Both AI products are young and change often. An adapter may break with a product update. The protocol keeps the damage inside one adapter.
		- Hand-written JSON code can have bugs a library would not. Limits, the conformance files and fuzzing reduce that; they do not remove it.
		- Git is a poor home for data that must be erasable. A site that collects personal data may need most collections kept on their hosts, which reduces what sync can do for it.
		- Snapshots grow. A Claude artifact's text storage limit, covered in [[Claude/Artifact/Q/How much storage comes with Claude artifacts?]], will be reached by a busy comment collection. The manifest will need a per-collection cap on rows shipped.
		- Other copies' rows are as old as the last publish. A site that needs readers on different hosts to see each other within minutes is the wrong fit.
		- A zero-crate rule makes contributing harder, and a fork that adds convenient crates could become the popular version. The CI check and a short written rationale are the defense.
	- ## How to tell it works
		- Property tests on the merge: merging the same pull twice equals merging it once; the order in which hosts are merged does not change the result; a pull from one host leaves every other host's rows untouched; the same rows always produce the same file.
		- A scripted fake adapter that stands in for a host, used in end-to-end tests that stop `apply` at each step and check that a rerun reaches the planned state.
		- A hostile adapter suite: ids shaped like paths, oversized and deeply nested JSON, control characters and escape sequences, rows that claim another host, an empty read of a `state` collection, unknown keys, and a text field carrying something token-shaped. Each must be refused or made harmless, and the test names say which.
		- A rebuild test: delete a copy, run `plan` and `apply`, and compare the new copy's digest with the record.
		- The dependency check in CI, and two independent builds of a release that produce identical files.
		- In use on the working repository: after a pull and an apply, `plan` prints nothing; no step of a publish or sync is written as prose for an agent to interpret; and the time from a reader's write to its appearance on the other copies equals the schedule's interval.
		- A newcomer's test, from [[My/Principle/Make the Right Thing Easy and the Wrong Thing Hard]]: a person who has read only `sitesync --help` and the manual page that ships with the program, per [[My/Principle/CLI/Centricity/Offline Tools]], publishes a site with one collection to Pages, and finds that the only way to bring in a reader's row is through a pull request.
