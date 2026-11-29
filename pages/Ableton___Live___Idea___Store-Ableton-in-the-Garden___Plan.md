see-also:: [[Ableton/Live/Idea/Store-Ableton-in-the-Garden/Plan/Discussion]]

- [[2026-11-28 Sat]]
	- [[AI/Response]] from [[Anthropic/Model/Claude/5/5/Opus]]
		- Plan for keeping whole Live projects in this garden under `assets/Ableton/Project/`, carrying out the recommendation on [[Ableton/Live/Idea/Store-Ableton-in-the-Garden]]. Sets and presets go in git as XML through a clean/smudge filter. Each project's `Samples/` folder goes to a new private [[Backblaze/B2]] bucket, `logseq-encode-garden-private`, through [[dvc]]. Rendered MP3s and images stay asset pages in the public bucket, `logseq-encode-garden`, as [[Logseq/Entity/Asset/B2]] describes.
		- ## Storage by file
			- Git, through the `ableton` filter, stored as XML: `.als` Sets, `.alc` clips, `.adg` rack presets and `.adv` device presets. All four are gzip-compressed XML; one factory `.adv` uses Live's binary format, and `gzip -dcf` passes it through unchanged.
			- Git, as is: `.agr`, `.ask` and `.xmp` files. Some `.agr` grooves are binary, so they stay out of the filter.
			- DVC, private bucket: the `Samples/` folder of each project, as one directory output whose `.dvc` file names `remote: private`. Recordings on this Mac are `.aif`, so this covers every audio format.
			- DVC, public bucket: MP3s, PNGs and other published outputs, through the existing `asset:*` tasks and the `logseq-encode-garden` mount.
			- Not decided: Max for Live `.amxd` devices. See the open question below.
			- Ignored: `Backup/` (git history replaces Live's timestamped copies), `*.asd` analysis files, which Live rebuilds, and the macOS `Icon\r` file.
		- ## Project folder convention
			- A project documents one garden page, its owner, such as a session `GitP/A/Session/26/11/06-Fri` or a template `GitP/A/Template/LPP-Seq`. The folder name is the owner's page name written the way [[Logseq/Entity/Asset]] writes file names: `___` for each `/` and hyphens for spaces.
				- ~~~
				  assets/Ableton/Project/GitP___A___Session___26___11___06-Fri/
				    .gitignore                              /Samples, /Backup, *.asd, Icon?
				    GitP___A___Session___26___11___06-Fri___Set.als       -> GitP/A/Session/26/11/06-Fri/Set
				    GitP___A___Session___26___11___06-Fri___Set___Alt.als -> GitP/A/Session/26/11/06-Fri/Set/Alt
				    Presets/                                .adg and .adv, filtered
				    Samples.dvc                             remote: private
				    Samples/                                Recorded, Processed, Imported (ignored by git)
				  ~~~
			- A Set file's name maps back to its Set page by turning `___` into `/`. The main Set is `<owner>___Set.als`; another Set in the same project adds a name, `<owner>___Set___<Name>.als`.
			- `mise run ableton:set:import --als <file> --performance '<owner>'` already writes `<owner>/Set` and its `<owner>/Set/Track/...` pages per [[Logseq/Entity/Ableton/Set]]. Its `source::` property would hold the Set's path from the repository root, so a reader can open the file from the page.
			- A Set page names its file in `source::` as text. A Markdown link to a git-tracked `.als` under `assets/` would make [[Logseq/Entity/Proxy/Page/mise/Task/sync]] copy the gzip working file into gitpa.
			- Live saves only into the primary checkout. A linked worktree holds the Sets but no `Samples/`, so an agent can edit a Set's XML on a branch and the PR shows the diff.
		- ## Experiment results
			- Run on [[2026-11-28 Sat]] in [codekiln/making-music](https://github.com/codekiln/making-music) (private), tracked in [making-music#1 Experiments for keeping Live projects in git and DVC](https://github.com/codekiln/making-music/issues/1).
			- ### Home-swap filter
				- [making-music#2 Clean/smudge filter that swaps the home folder](https://github.com/codekiln/making-music/issues/2): on the LPP-Seq and Pattern A and B templates and two session Sets, clean then smudge gave back Live's XML unchanged. Clean twice changed nothing, two clones wrote the same `.als`, and a clone with another `$HOME` got that home folder in every path.
				- After clean, no username was left in the four Sets. Before clean they held it on 48, 0, 274 and 463 lines, all in `FileRef/Path`.
				- Seven saved versions of one session Set took 1.5 MB of git storage through the filter and 7.2 MB as Live's gzip files.
				- A plain `git clone` with the filter already configured fails when the smudge script is a file in the same repository: git writes the Sets before the script. Configuring the filter in each clone after checkout avoids it.
			- ### Leak check
				- [making-music#3 Pre-commit check for gzip and home-folder leaks in staged Sets](https://github.com/codekiln/making-music/issues/3): the check reads staged blobs and refuses gzip, non-XML, the current `$HOME` and the username, including the username as a folder name in a `RelativePath`.
				- A rule against every `/Users/<name>` path refused all four real Sets: each holds three paths from factory presets naming the home folders of people at Ableton. [making-music#9](https://github.com/codekiln/making-music/pull/9) dropped that rule. CI runs as another user, so it sees a username only through a `SET_LEAK_NAMES` repository secret.
			- ### DVC with two keys
				- [making-music#4 DVC Samples folder routed to a private B2 remote](https://github.com/codekiln/making-music/issues/4) used the logseq-garden bucket as the private remote and logseq-encode-garden as the public one, each with its own key, under `experiments/making-music/dvc/`.
				- A stub `Samples.dvc` keeps `remote: private` through `dvc add` and a re-add. `dvc add` writes `/Samples` to the project's `.gitignore`, and the `.als` stays tracked. `*.asd` in `.dvcignore` keeps analysis files out.
				- With one key per bucket, a plain `dvc push` or `dvc pull` fails with a 403 on the other bucket. Every task names its `.dvc` targets and its remote. An untargeted `dvc pull -r public` still reads the private `.dir` object and fails.
				- `dvc status -c` reports a private object in sync when it is missing. `dvc data status --not-in-remote --granular` with `-r private` finds it.
				- B2 keeps a deleted object as a hidden version, so deleting from a bucket means deleting every version.
			- ### Tests in Live
				- [making-music#5 Open filtered Sets in Live](https://github.com/codekiln/making-music/issues/5), in Live 12.4.16 on scratch copies.
				- The LPP-Seq Set checked out through the filter opened with no missing files, and Producer Pal answered from it, so `Producer_Pal.amxd` loaded.
				- Live refuses to save a Set whose folder has no `Ableton Project Info` folder: "The Live Set you are about to save is located outside of a Project folder." Git doesn't keep an empty folder, so each project needs a file inside `Ableton Project Info/`. An empty `.gitkeep` is enough: with only that file in the folder, Live saved without asking.
				- After a tempo change and back, a save rewrote 42 lines of the stored XML: view state such as `SelectedToolPanel` and `CurrentTime`, renumbered `NamedRemoteableKeyMidi` ids, the Producer Pal device's stored state, and the type 1 `RelativePath` of factory presets, recomputed because the scratch folder sat at another depth. No home folder came back into the stored XML.
				- The save also wrote `Backup/` and an empty `.aif` in `Samples/Recorded/` for the armed track. Both folders are ignored.
				- A copy of a session project with every home-folder `Path` rewritten to a folder that doesn't exist still found all its type 3, 5 and 6 references: Live reads `RelativePath` for those. The 85 missing files were all type 1 references, relative to the Set's own folder, which break whenever the project sits somewhere else. Collect All and Save turns them into type 3.
				- Live opens an uncompressed `.als` and writes gzip again when it saves.
		- ## Steps
			- ### Private bucket and credentials
				- DONE Create the B2 bucket `logseq-encode-garden-private` with private access, and an application key restricted to it. Store the key in [[1Password]] and add a [[fnox]] profile for it, `private-assets`, beside `assets` in `fnox.toml`.
					- Created 2026-11-28 with SSE-B2 encryption, like `logseq-garden`. The key can list and read the bucket and read, write and delete files, and is refused on other buckets. Its [[1Password]] item is `backblaze-b2-logseq-encode-garden-private-key`, and `fnox.toml` refers to it by item ID.
				- DONE Add the remote to `.dvc/config`: `['remote "private"']`, `url = s3://logseq-encode-garden-private/dvc/`, `endpointurl = https://s3.us-east-005.backblazeb2.com`. Leave `core.remote = garden`; the 835 existing `.dvc` files rely on it.
					- `ableton:project:add`, `push`, `offload` and `fetch` moved a test sample through the bucket with their default remote and profile, after the local DVC cache was deleted. The test objects were then deleted.
			- ### The `ableton` filter
				- DONE Add a root `.gitattributes`: `assets/Ableton/Project/**/*.als filter=ableton -merge`, and the same line for `.alc`, `.adg` and `.adv`. `-merge` makes two branches that both changed a Set stop with a conflict, since a line merge can produce XML Live can't load.
				- DONE Put the clean and smudge scripts in `mise-tasks/ableton/filter/lib/`, and write `mise run ableton:filter:install`, which sets `filter.ableton.clean` and `filter.ableton.smudge` in one clone and checks out the project's Live files through them. The filter is set per clone, never in the global gitconfig, since a global filter would run during `git clone` before the scripts exist. A clone without it checks out plain XML, which Live opens. `git worktree add` also writes `assets/` before `mise-tasks/`, so the smudge command passes XML through unchanged when its script isn't there yet. `filter.ableton.required` stays off.
				- DONE Add a [[lefthook]] pre-commit check, `mise run ableton:filter:check --staged`, that refuses a staged Live file under `assets/Ableton/Project/` stored as gzip or as anything other than XML. The same check runs on every tracked file in CI.
				- DONE Check the staged XML (`git show :<path>`) for the home folder and the username. `ableton:filter:check` does it, since the identity guard reads the working file, which is gzip. In CI the runner is another user, so the check sees a username only through a `SET_LEAK_NAMES` repository secret.
					- The secret was added on [[2026-11-29 Sun]], and the check passed on main with it.
			- ### Project tasks
				- DONE Write `ableton:project:add <owner>`. It checks that the owner page exists, that the folder name matches it, and that every sample reference in each Set is relative to the project, which Collect All and Save does ([[Ableton/Live/UG/05 Managing Files and Sets/07 Collecting External Files]]). Then it writes the project `.gitignore`, adds an empty `Ableton Project Info/.gitkeep` so git keeps the folder Live needs to save, writes a stub `Samples.dvc` holding `path: Samples` and `remote: private`, runs `dvc add`, and stages the Sets.
					- Built as `mise run ableton:project:add <owner>`, with `--dry-run`. It refuses a sample referenced relative to the Set's own folder or by an absolute path alone, and accepts Project, Pack, User Library and built-in references. On the 26.11.09 session Set it named the same 85 samples Live reported missing when the project sat in another folder. Empty `.aif` files Live writes for armed tracks don't count as samples.
				- DONE Write `ableton:project:push`, `ableton:project:fetch` and `ableton:project:offload`, running DVC with `-r private` under the private fnox profile. `offload` checks `dvc data status --not-in-remote` before deleting `Samples/` and its cache entries; `dvc status -c` skips outputs routed to their own remote.
					- They run DVC under the fnox profile `private-assets` with `-r private` and each project's `Samples.dvc` as targets. `offload` deletes the `Samples/` working folder only, and the local DVC cache keeps its copy. On [[2026-11-28 Sat]], in a scratch repository whose `private` remote pointed at the logseq-garden bucket's `experiments/` prefix, `offload` refused before `push` and again after a new take was added, `push` sent 3 files, and `fetch` restored the folder with the cache deleted. The test objects were purged afterward, hidden versions included.
				- DONE Add a check that every `.dvc` file under `assets/Ableton/Project/` names `remote: private`. `ableton:filter:check` does it in the lefthook command and in CI.
				- DONE Add `*.asd` to `.dvcignore`.
			- ### Garden pages
				- DONE Write [[Logseq/Entity/Ableton/Project]] for the folder convention above, linked from [[Logseq/Entity/Ableton/Set]].
				- DONE Add Live projects to [[My/AI/Rule/Logseq/Store binary files in B2 through DVC]]: Sets and presets go in git as XML, `Samples/` goes to the private bucket.
				- DONE Fix [[Ableton/File/.agr]], which calls every groove binary.
			- ### Pilot
				- DONE Copy [[GitP/A/Template/Pattern A and B]] into `assets/Ableton/Project/GitP___A___Template___Pattern-A-and-B/`. Open the smudged Set in Live 12 from the garden checkout, save it, and read the XML diff.
					- On [[2026-11-28 Sat]] the Set went in through the filter as 19,079 lines of XML. Live 12.4.16 opened it from the garden with no missing files and recognized the folder as a Project.
					- Live 12 doesn't enable Save after a change that is then reversed, so the diff came from Save a Copy. It differed from the stored XML on 2,659 lines: Live 12 upgrading a Live 11 Set, with new elements such as `MpePitchBendUsesTuning` and `LomId`, `NeedRefreeze` dropped, and Core Library paths moved from Live 11 to Live 12. No home folder or username appeared. The first commit after a Live 12 save carries that upgrade once; the LPP-Seq test showed a later save rewrites about 40 lines.
					- The DVC asset stays, since [[GitP/mise/Task/ableton/sync]] copies it for each episode. Opening the Set wrote empty `.aif` files into `Samples/Recorded/` for its armed tracks, which `.gitignore` covers.
				- TODO Move [[GitP/A/Template/LPP-Seq]] the same way, then `dvc remove` both `GitP___A___Template___*___Asset___Set.als.dvc` files and update their asset pages.
					- On [[2026-11-28 Sat]] `ableton:project:add` put a copy in `assets/Ableton/Project/GitP___A___Template___LPP-Seq/`. Its 48 home-folder paths are stored as `~/`. Its samples are User Library references, so it has no `Samples/`. The DVC asset, and the old object holding the username in the public bucket, are still there.
				- DONE Move one session project out of `~/Documents/ableton/GitP/`, run `ableton:project:add` and `ableton:set:import`, and push its samples.
					- On [[2026-11-29 Sun]] [[GitP/A/Session/26/11/23-Mon]] went in as `assets/Ableton/Project/GitP___A___Session___26___11___23-Mon/`. It's a copy: the original in `~/Documents` is untouched, and the exported episode WAV at the project's top level wasn't copied.
					- 133 of its 272 sample references pointed at 35 recordings, 445 MB, in `User Library/Samples/Recorded/`. They were MicroFreak takes from 2026-09-25 to 2026-11-18, carried into the Set from earlier Sets. Collect All and Save, with Files from User Library set to Yes and Factory Packs left at No, copied them into the project's `Samples/Recorded/`. All 272 references now point inside the project, and Live opened it with no missing files.
					- `ableton:project:push` sent `Samples/` to the private bucket: 63 files, 1.4 GB.
					- Collect All and Save also copied the [[Ableton/Live/ProducerPal]] device, 11 MB, into `Presets/`. It isn't committed. A clone without it opens the Set with that one device missing.
					- The Set pages are [[GitP/A/Session/26/11/23-Mon/Set]].
		- ## Open questions
			- How should Max for Live devices be stored?
				- On [[2026-11-29 Sun]] the 51 session Sets under `~/Documents/ableton/GitP/` used three devices: `Producer_Pal.amxd` in 3 Sets and `MF Number Pad.amxd` in 1, both from the User Library, and `MIDI Monitor.amxd` in 1, built into Live.
				- `MF Number Pad.amxd` is codekiln's own device, [[Ableton/Live/Device/Max/MF-Number-Pad]], 6.6 KB: the `ampf` header, then the patch as plain JSON, which a diff driver can show per [[Ableton/File/.amxd]]. A copy is already a public DVC asset of [[Launchpad/Idea/Pick-MicroFreak-Presets-through-Live]].
				- `Producer_Pal.amxd` is [[Ableton/Live/ProducerPal]], 11 MB, a frozen device whose patch is compressed (`mx@c`), so a diff shows nothing readable. Collect All and Save copied it into the 23-Mon project's `Presets/`, where it sits uncommitted.
				- Options: keep codekiln's own devices in git as is under each project's `Presets/`, like `.agr` grooves; leave third-party devices out and install them into the User Library on each Mac; or send frozen devices to the private bucket.
			- The clean filter swaps the home folder for `~` and the smudge filter restores it, per [[Ableton/Live/Idea/Store-Ableton-in-the-Garden/Plan/Discussion/Analysis/Opus/26/11/28/0738 ET Swap the home folder for a tilde in the filter and restore it on checkout]]. The tests in Live passed.
			- Should samples imported from factory packs go to the private bucket, or stay ignored, since Live can restore them from the pack?
				- On [[2026-11-28 Sat]] none of the 51 session Sets under `~/Documents/ableton/GitP/` referenced a sample from a Pack. Their 4,977 sample references were 2,480 to the User Library, 1,732 to the Project and 765 to the Set's own folder. The only file in a `Samples/Imported/` folder was `GitP Orientation.wav`. Nothing calls for a rule about Pack samples yet.
			- The User Library samples those Sets reference stay outside every project, so neither DVC remote holds them. Should Collect All and Save also collect User Library files into each project, or should the User Library get its own private backup?
				- `User Library/Samples/Recorded/` holds 214 recordings. A likely cause, not yet confirmed in Live: a Set opened from a template in `User Library/Templates/` records into the User Library until it's saved as its own project.
			- Does the loose-recording private mount on [[dvc/Q/Can DVC keep files with certain extensions in a different remote from the rest, so lossless audio goes to a private B2 bucket?]] still need building once projects carry their own samples? The WAV behind the `dvc.yaml` MP3 stage is the one file that needs it today.
			- The plan follows [[My/Principle/Balance/Risk vs Reward/wrt Privacy - Make Things As Public As They Can Be]]: Sets and pages are public, uncompressed audio is private. A `.dvc` file still publishes each sample folder's size and hash.
