logseq-entity:: [[Logseq/Entity/Definition]]

- # Ableton Project
	- In this garden, an **Ableton Project** is an [[Ableton/Live]] Project folder under `assets/Ableton/Project/` that holds the Sets, presets and samples behind one garden page.
	- ## Names
		- Each project belongs to one garden page, its owner, such as a session `GitP/A/Session/26/11/06-Fri` or a template `GitP/A/Template/LPP-Seq`.
		- The folder name is the owner's page name written the way [[Logseq/Entity/Asset]] writes file names: `___` for each `/` and hyphens for spaces.
		- A Set file's name maps back to its Set page by turning `___` into `/`. The main Set is `<owner>___Set.als`; another Set in the same project adds a name, `<owner>___Set___<Name>.als`. Set pages follow [[Logseq/Entity/Ableton/Set]].
	- ## Folder
		- ~~~
		  assets/Ableton/Project/GitP___A___Session___26___11___06-Fri/
		    Ableton Project Info/.gitkeep           empty
		    GitP___A___Session___26___11___06-Fri___Set.als       -> GitP/A/Session/26/11/06-Fri/Set
		    GitP___A___Session___26___11___06-Fri___Set___Alt.als -> GitP/A/Session/26/11/06-Fri/Set/Alt
		    Presets/                                .adg, .adv and .amxd
		    Samples.dvc                             remote: private
		    Samples/                                Recorded, Processed, Imported
		  ~~~
	- ## Storage
		- Git, as XML: `.als` Sets, `.alc` clips, `.adg` rack presets and `.adv` device presets. Live saves them gzip-compressed. The `ableton` clean filter stores the XML with the home folder replaced by `~`, and the smudge filter puts the clone's home folder back on checkout.
		- Git, as text: Max for Live `.amxd` devices that aren't frozen, such as [[Ableton/Live/Device/Max/MF-Number-Pad]]. The `amxd` clean filter stores the patcher JSON under a short manifest, and the smudge filter rebuilds the `.amxd` Live loads. A frozen device, such as [[Ableton/Live/ProducerPal]], stays in the User Library.
		- Git, as is: `.agr`, `.ask` and `.xmp` files. Some `.agr` grooves are binary ([[Ableton/File/.agr]]).
		- Git, `Ableton Project Info/.gitkeep`: an empty file that keeps the folder in git. Live refuses to save a Set whose folder has no `Ableton Project Info` folder, and with only the `.gitkeep` inside it, Live saves without asking.
		- DVC, private [[Backblaze/B2]] bucket: the `Samples/` folder, as one directory output. `Samples.dvc` names `remote: private`; without that line the next `dvc push` sends the samples to the public bucket.
			- Only recordings a Set uses go to the bucket. A file in `Samples/` that no Set in the project references stays out: Live keeps the recording after its clip is deleted, so `Samples/` collects takes nothing plays. `ableton:project:add` refuses the project and lists those files until they're deleted or used in a Set.
			- A file a Set references only from a take lane does go to the bucket. A take lane holds a track's earlier takes, which don't play but can be swapped back in while editing. `ableton:project:add` lists those files, so a project with many of them can be trimmed in Live first.
			- Empty `.aif` files, `.asd` analysis files and `.DS_Store` don't count as recordings.
		- Ignored, by the garden's root `.gitignore`: `Samples/`, which DVC tracks; `Backup/`, since git history replaces Live's timestamped copies; `*.asd` analysis files, which Live rebuilds; the empty `.amxd_devpath` Collect All and Save leaves beside the devices it copies; and the macOS `Icon?` file. Live writes an empty `.aif` into `Samples/Recorded/` for each armed track when it opens a Set.
		- Rendered MP3s and images of a project stay asset pages in the public bucket, as [[Logseq/Entity/Asset/B2]] describes.
	- ## Before adding a project
		- In Live, run Collect All and Save ([[Ableton/Live/UG/05 Managing Files and Sets/07 Collecting External Files]]) on each Set.
		- Live stores a `RelativePathType` with each file reference. Type 1 references are relative to the Set's own folder and break when the project sits in another folder. Type 3 (Project), 5 (Pack) and 6 (User Library) references resolve through `RelativePath` wherever the project sits. Collect All and Save turns type 1 references into type 3.
	- ## Templates
		- A template carries no recordings except a short `silence` clip. Every Set made from a template inherits its clips and their files, and the files get copied and backed up with each new project, so a recording left in a template turns up in every session after it.
		- Take lanes are where they hide. A track's earlier takes stay in its take lanes after recording, out of sight, and a template saved from a Set keeps them.
		- `mise run ableton:template:clean <file>` removes the audio clips in a template's take lanes and points each Session clip named `silence` at `User Library/Samples/Imported/silence.aif`, one beat of digital silence. Clips on the main lanes, MIDI takes and devices stay. It works on the garden copy and on the template in the User Library alike.
		- The commit check refuses a Set in a template project, a folder with `___Template___` in its name, that has an audio clip in a take lane.
	- ## Working with a project
		- Live saves only into the primary checkout. A linked worktree holds the Sets as plain XML, the devices as text, and no `Samples/`, so a Set's XML or a device's patcher JSON can change on a branch and the pull request shows the diff. Live opens plain XML too.
		- A Set page names its file in `source::` as text, the path from the repository root. A Markdown link to a git-tracked `.als` under `assets/` would make [[Logseq/Entity/Proxy/Page/mise/Task/sync]] copy the gzip working file into gitpa.
	- ## Tasks
		- `mise run ableton:filter:install`, run once inside each new clone of the garden: writes the `ableton` and `amxd` filter commands into the clone's `.git/config`, then writes the project's Sets and devices into the folder again through them. Without it, a clone holds Sets as plain XML, which Live opens, and devices as text, which Live can't load. `--check` names each device whose file in the checkout is still text.
			- GitHub never runs the filters. Its file view and raw downloads give the text stored in git, and the website build checks the garden out without this task, so a device there is text too. A device meant for download also goes on B2, under its asset page ([[Logseq/Entity/Asset/B2]]).
		- `mise run ableton:project:add <owner>`: checks the owner page, the Set names and the sample references, refuses files in `Samples/` that no Set references, writes `Ableton Project Info/.gitkeep` and the `Samples.dvc` stub, runs `dvc add` and stages the project.
		- `mise run ableton:project:push`, `ableton:project:fetch` and `ableton:project:offload`: move a project's `Samples/` to and from the private remote. They use the private bucket `logseq-encode-garden-private` through the [[fnox]] profile `private-assets`, whose key they read from the main checkout's `fnox.local.toml`, never from 1Password. Without that cache they stop and print the `fnox sync` command that writes it. [[Logseq/Entity/Asset/B2]] covers the B2 keys.
		- `mise run ableton:set:import --als <Set> --performance <owner>`: writes the Set and Track pages.
		- `mise run ableton:template:clean <file>`: clears a template's take lanes and fixes its silence clips, per Templates above.
		- A pre-commit check, `mise run ableton:filter:check`, refuses a Live file stored as gzip or holding the home folder or username, and a `Samples.dvc` without `remote: private`. It also refuses a device that isn't the amxd text form, is frozen, or holds the home folder or username. CI runs it on every tracked project file.
	- ## Examples
		- [[GitP/A/Template/Pattern A and B/Set]]
		- [[GitP/A/Template/LPP-Seq/Set]]
	- ## Related
		- [[Ableton/File]] lists the file types a project holds.
