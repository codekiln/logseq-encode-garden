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
		    .gitignore                              /Samples, /Backup, *.asd, Icon?
		    Ableton Project Info/.gitkeep           empty
		    GitP___A___Session___26___11___06-Fri___Set.als       -> GitP/A/Session/26/11/06-Fri/Set
		    GitP___A___Session___26___11___06-Fri___Set___Alt.als -> GitP/A/Session/26/11/06-Fri/Set/Alt
		    Presets/                                .adg and .adv
		    Samples.dvc                             remote: private
		    Samples/                                Recorded, Processed, Imported
		  ~~~
	- ## Storage
		- Git, as XML: `.als` Sets, `.alc` clips, `.adg` rack presets and `.adv` device presets. Live saves them gzip-compressed. The `ableton` clean filter stores the XML with the home folder replaced by `~`, and the smudge filter puts the clone's home folder back on checkout.
		- Git, as is: `.agr`, `.ask` and `.xmp` files. Some `.agr` grooves are binary ([[Ableton/File/.agr]]).
		- Git, `Ableton Project Info/.gitkeep`: an empty file that keeps the folder in git. Live refuses to save a Set whose folder has no `Ableton Project Info` folder, and with only the `.gitkeep` inside it, Live saves without asking.
		- DVC, private [[Backblaze/B2]] bucket: the `Samples/` folder, as one directory output. `Samples.dvc` names `remote: private`; without that line the next `dvc push` sends the samples to the public bucket.
		- Ignored: `Backup/`, since git history replaces Live's timestamped copies; `*.asd` analysis files, which Live rebuilds; and the macOS `Icon?` file.
		- Rendered MP3s and images of a project stay asset pages in the public bucket, as [[Logseq/Entity/Asset/B2]] describes.
	- ## Before adding a project
		- In Live, run Collect All and Save ([[Ableton/Live/UG/05 Managing Files and Sets/07 Collecting External Files]]) on each Set.
		- Live stores a `RelativePathType` with each file reference. Type 1 references are relative to the Set's own folder and break when the project sits in another folder. Type 3 (Project), 5 (Pack) and 6 (User Library) references resolve through `RelativePath` wherever the project sits. Collect All and Save turns type 1 references into type 3.
	- ## Working with a project
		- Live saves only into the primary checkout. A linked worktree holds the Sets but no `Samples/`, so a Set's XML can change on a branch and the pull request shows the diff.
		- A Set page names its file in `source::` as text, the path from the repository root. A Markdown link to a git-tracked `.als` under `assets/` would make [[Logseq/Entity/Proxy/Page/mise/Task/sync]] copy the gzip working file into gitpa.
	- ## Planned
		- [[Ableton/Live/Idea/Store-Ableton-in-the-Garden/Plan]] plans the `ableton` filter in this garden, the private bucket `logseq-encode-garden-private`, and the tasks `ableton:filter:install`, `ableton:project:add`, `ableton:project:push`, `ableton:project:fetch` and `ableton:project:offload`. Until those land, no project lives under `assets/Ableton/Project/`.
	- ## Related
		- [[Ableton/File]] lists the file types a project holds.
