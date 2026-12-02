author:: [[Anthropic/Model/Claude/5/5/Opus]]
see-also:: [[Ableton/File/.amxd]], [[Ableton/Live/UG/05 Managing Files and Sets/07 Collecting External Files]]

- # Store own devices as text through a filter and leave third-party frozen devices in the User Library
	- ## What an .amxd holds
		- An `.amxd` is a run of chunks, each a four-letter tag, a little-endian length and the data. `ampf` names the device type, such as `mmmm` for a MIDI Effect, `meta` holds a small flags value, and `ptch` holds the patch. Some old devices have no `meta`, and Ableton's own devices add a `ciph` chunk and encrypt the patch. Ableton's [amxd_textconv.py](https://github.com/Ableton/maxdevtools/blob/main/maxdiff/amxd_textconv.py) reads the same layout.
		- [[Ableton/Live/Device/Max/MF-Number-Pad]] is unfrozen. Its `ptch` is the patcher JSON, indented with tabs and followed by a NUL. The JSON is identical to [[Launchpad/Idea/Pick-MicroFreak-Presets-through-Live/Asset/Device/MF-Number-Pad/maxpat]].
		- [[Ableton/Live/ProducerPal]] is frozen ([[c74/max/freezing/frozen]]). Its `ptch` is an `mx@c` collective: a short header pointing to a directory, `dlst`, at the end, and before it the device's files back to back. Each directory entry gives one file's name, type, size, offset, version, flags and modification date, the fields [freezing_utils.py](https://github.com/Ableton/maxdevtools/blob/main/maxdiff/freezing_utils.py) parses.
			- Producer Pal holds 24 files: its patcher, four `.maxpat` subpatchers, `mcp-server.mjs` (5.7 MB), `chat-ui.html` (3.6 MB), `live-api-adapter.js` (1.6 MB), an SVG logo and 14 license texts. All of them are plain text. Nothing is compressed: `mx@c` marks the collective format.
			- Other frozen devices on this Mac embed binary files too: compiled externals (`.mxo`, `.mxe64`), PNG images and AIFF or WAV samples. A few keep stale data after the directory, left from an earlier save.
		- Neither device holds the home folder or the username. Producer Pal's patcher names its author's `~/workspace/producer-pal` as the folder its license files came from, and its JavaScript has `userfolder:/Users/me/...` as an example in a comment. A scan of the 273 `.amxd` files in the User Library, the Packs and the Live application on [[2026-12-01 Tue]] found the home folder or username in none of them.
		- ### .amxd_devpath
			- Collect All and Save left an empty `.amxd_devpath` beside the two devices it copied. The User Library's `Max MIDI Effect` folder has one with the same timestamp as its `Producer_Pal.amxd`.
			- The name appears in the Max binary inside Live 12.4.16, among Max's project code beside `.maxproj` and the Development Path Type setting, and not in Live's own binary. The [Max 8 reference for project](https://docs.cycling74.com/legacy/max8/refpages/project) gives `devpathtype` the values disabled, relative to device and absolute. Producer Pal's project sets it to relative to device, with `devpath` set to `.`. MF Number Pad's sets it to disabled.
			- That points to Max writing the file to mark a device's own folder as its development folder. A new one appeared in the project folder during Collect All and Save, so git can ignore it.
	- ## A filter that stores the text and rebuilds the device
		- A prototype clean filter writes a device as text: one JSON line for each chunk and each directory entry, then each file under a label line. A file goes in as text when it is UTF-8 with no NUL inside, and as base64 otherwise. Smudge rebuilds the `.amxd` and recomputes every length and offset, so the patcher JSON can be edited by hand. Clean rebuilds the device from its own output before writing it, and stores the input unchanged when the rebuild differs or the device is encrypted.
		- MF Number Pad as clean writes it:
			- ~~~
			  amxd-text v1
			  {"chunk": "ampf", "hex": "6d6d6d6d"}
			  {"chunk": "meta", "hex": "00000000"}
			  {"chunk": "ptch", "form": "patcher", "enc": "text", "nul": 1}
			  @@amxd-entry 1 patcher
			  {
			  	"patcher": {
			  		"fileversion": 1,
			  ~~~
		- Results in a scratch repository on [[2026-12-01 Tue]]:
			- Both devices came back identical to Live's files, by `cmp`, after clean and smudge, after a checkout, and in a fresh clone once the filter was configured there. Clean run on its own output changed nothing.
			- So did all 248 unencrypted devices on this Mac. The 25 encrypted ones were stored unchanged.
			- After a wider `devicewidth` was typed into the stored JSON, smudge wrote a device whose `ptch` length matched and whose patcher parsed, and `git diff` showed the one changed line.
			- A clone without the filter checks out the text form, which Live can't load. A Set in the same clone is plain XML, which Live opens.
			- Packed by git, MF Number Pad takes 2 KB and Producer Pal 2.8 MB.
		- Stored as is, a device counts as binary in git because of the NULs in its header, so a pull request shows no diff. maxdiff's textconv driver shows a summary in a local `git diff` only.
		- In [[Person/codekiln/GitHub/alits]], a filter that cleaned `.amxd` files with `awk 'NR>1'` and smudged them with `cat` dropped one more line from each device on every commit. Its devices now start partway into the patcher, with no `ampf` header. The prototype stores a device as text only when the text rebuilds the original.
	- ## What breaks for a frozen device
		- The round trip works, but the text form doesn't diff usefully.
			- `mcp-server.mjs` and `chat-ui.html` are bundles with lines up to 219,000 characters long, so each Producer Pal release rewrites most of 11 MB of text, and GitHub doesn't render a diff that size.
			- Binary files inside a frozen device go in as base64 and show no diff. 24 of the 248 text forms on this Mac hold one.
			- Each file's modification date is in the text, so refreezing changes those lines even when the files are the same.
			- An edit to the frozen copy never reaches the source its author freezes from.
		- The [maxdiff README](https://github.com/Ableton/maxdevtools/tree/main/maxdiff) recommends committing a device's dependencies unfrozen and leaving the frozen device out of the repository.
		- [Ableton's help article on Collect All and Save](https://help.ableton.com/hc/en-us/articles/209069749-Max-for-Live-devices-stop-working-after-Collect-All-and-Save) says a frozen device stays out of the Project folder. On [[2026-12-01 Tue]] Collect All and Save copied the frozen Producer Pal into `Presets/` anyway.
	- ## Symlinks
		- Ableton's manual and help center say nothing about linked devices. Ableton [recommends keeping Max for Live devices in the User Library](https://help.ableton.com/hc/en-us/articles/6195586576146-Saving-Max-for-Live-devices-in-Templates) and warns that redundant copies of a device can block updates to it.
		- The Max reports are old and disagree. In a [Cycling '74 thread on Live devices as Max projects](https://cycling74.com/forums/working-on-live-devices-as-max-projects), a device project folder linked into the Max for Live Devices folder loaded the `.amxd` without its JavaScript or abstractions, and later worked after a "Resolve Search Path Aliases" option was turned on. In [another thread](https://cycling74.com/forums/help-getting-max-to-follow-symlinks), a Cycling '74 developer wrote that Max doesn't support symlinks. No string with that option's name appears in the Max 9 inside Live 12.4.16.
		- Git stores a symbolic link ([[OS/File/System/Link/Soft]]) as the text of its target. A project device linked to the User Library by an absolute path stores `$HOME/Music/Ableton/User Library/...`, username included, and neither `ableton:filter:check` nor the identity guard reads a link's target. A relative link climbs 11 folders from the project's `Max MIDI Effect` folder to the home folder, so it works from the primary checkout only: from a worktree under `.worktrees/` it points into `~/ghq/github.com/`.
		- A User Library entry that links into the garden keeps git out of it. What Live writes into the Set for such a device, and whether a save in Max keeps the link, are untested.
		- A reference to the User Library and an install step do what a link would do, so links stay in the tests below.
	- ## Options by device
		- ### codekiln's own devices, such as MF Number Pad
			- Git through an `amxd` filter (recommended): the project folder is complete, a pull request shows the patcher diff, and an edit to the JSON on a branch checks out as a working device. Each clone needs the filter, like the `ableton` filter. A clone without it holds a device Live can't load.
			- Git as is: nothing to set up, and every clone holds a working device. A pull request shows each change as a binary file.
			- DVC, private bucket: no diff, and private storage for a device that is already public as [[Launchpad/Idea/Pick-MicroFreak-Presets-through-Live/Asset/Device/MF-Number-Pad/amxd]].
			- User Library only, with an install step: a clone opens the Set with the device missing until it is installed, and the device's history sits outside the Sets that use it.
		- ### Third-party frozen devices, such as Producer Pal
			- User Library with an install step (recommended): the Set references `Presets/MIDI Effects/Max MIDI Effect/Producer_Pal.amxd` relative to the User Library, `RelativePathType` 6, as it did before Collect All and Save. Every Set loads the copy installed on that Mac, which is upgraded along with the remote script and MCP server Producer Pal also installs. The [[GitP/A/Template/LPP-Seq]] test on [[2026-11-28 Sat]] loaded Producer Pal through such a reference from a filtered checkout.
				- Collect All and Save with Files from User Library set to Yes, which the [[GitP/A/Session/26/11/23-Mon]] project needed for its recordings, collects the devices too. Afterward the project copy can be deleted and the `MxPatchRef` set back to type 6. The two references differ only in `RelativePathType` and `Path`. Their `RelativePath` is the same string, since a project's `Presets/` mirrors the User Library's folders.
				- When a project has no User Library recordings to collect, leaving Files from User Library unchecked keeps the devices where they are, per the help article on Collect All and Save.
			- DVC, private bucket: each project keeps the device version its session used, and DVC stores one object per version however many projects hold it. Each Set then loads its own copy after Producer Pal is upgraded on the Mac, the redundant copy Ableton warns about.
			- Git, through the filter or as is: 11 MB of another author's code per release in a public repository's history, with no useful diff. Producer Pal's MIT license allows it.
	- ## Changes to the garden
		- DONE `.gitattributes`: `assets/Ableton/Project/**/*.amxd filter=amxd -merge -text`. `-text` keeps codekiln's `core.autocrlf = input` from changing a device that holds CRLF.
		- DONE The filter script, `amxd_filter.py`, beside the `ableton` filter in `mise-tasks/ableton/filter/lib/`, configured by `ableton:filter:install`. `test_amxd_filter.py` runs the round trip in CI.
		- DONE `ableton:filter:check`: refuse a staged `.amxd` under `assets/Ableton/Project/` that isn't the text form, is frozen, or holds the home folder or username.
		- DONE `.gitignore`: `/assets/Ableton/Project/**/.amxd_devpath`.
		- DONE `ableton:filter:install --check`: list each device still in text form in the working tree.
		- DONE Commit `MF Number Pad.amxd` to the [[GitP/A/Session/26/11/25-Wed]] project's `Presets/` through the filter. `Producer_Pal.amxd` stays uncommitted.
		- TODO `ableton:project:add`: for a frozen device in `Presets/`, set the Set's reference back to the User Library and delete the copy, once the tests below pass.
	- ## A clone without the filter
		- The repository keeps each Max device as text, which Live can't load. When git writes a device into a checkout's folder, the `amxd` filter turns that text back into the `.amxd` file Live loads. The `ableton` filter does the same for Sets: the repository keeps a Set as plain XML with `~` in place of the home folder, and the filter writes the gzip file Live saves, with this Mac's home folder in its paths.
		- Git reads filter commands from a clone's `.git/config`, which isn't committed, so a new clone of the garden has neither filter and writes each device as text. Run `mise run ableton:filter:install` once inside each new clone. The task writes both filter commands into that `.git/config`, then writes the project's Sets and devices into the folder again through the filters. It lives in the garden's `mise-tasks/` folder, so mise finds it only inside the garden.
		- A worktree made with `git worktree add` reads the `.git/config` of the clone it came from, so it has both filters already. It still holds its devices as text: git writes `assets/` before `mise-tasks/`, so the filter's script isn't in the worktree yet when git writes a device. Live opens Sets from the primary checkout, so this matters only for a Set opened from a worktree. Running the task inside the worktree fixes its devices.
		- `mise run ableton:filter:install --check` says whether both filters are set, and names each device under `assets/Ableton/Project/` whose file in the checkout is still text. It changes nothing.
		- On [[2026-12-02 Wed]] in Live 12.4.16, a fresh clone without the filter showed "does not contain a usable Max device" for MF Number Pad. A fresh clone after `ableton:filter:install` loaded the device from its own `Presets/`: [[Ableton/Live/Experiment/MF-Number-Pad-from-a-Fresh-Clone]].
		- ### The filters in the global gitconfig
			- Both filters can go in `chezmoi/dot_gitconfig` in [[My/Dotfiles]], beside the `git lfs` filter already there, using the lines `ableton:filter:install` writes. Each line names its script by a path from the garden's top folder, such as `mise-tasks/ableton/filter/lib/amxd_filter.py`. Git runs a filter command in the top folder of the clone or worktree it is writing, even when `git` was started in a subfolder, so one line finds the script in the primary checkout and in each worktree. Tested on [[2026-12-01 Tue]] with git 2.56.1 in scratch repositories; a test in `test_amxd_filter.py` runs the same clone.
			- The global lines don't remove the install step. A new clone or worktree still writes its devices as text, because git writes `assets/` before `mise-tasks/` and the smudge command finds no script, so it passes the text through. The `preconfigured` clone in [[Ableton/Live/Experiment/MF-Number-Pad-from-a-Fresh-Clone/Log/26/12/02-Wed]] did the same. The device becomes the `.amxd` Live loads when git writes it again, which `ableton:filter:install` does.
			- A smudge command that falls back to the script in the commit being checked out, `git cat-file blob "HEAD:$f"` run through `python3 -c`, wrote the working device during `git clone` and `git worktree add` in the same test, with no second step. It wrote text when switching to a branch from one that predates the filter, because HEAD names the old commit while git writes the files.
			- In a gitconfig file, `;` starts a comment unless the value is in double quotes, and `git config --global` adds them. A smudge line typed without them was cut at its first `;`, and the clone checked out an empty device.
			- `--check` compares the filter commands git would use with the task's own lines, so a global line worded differently reports "not configured". Running the task then writes its lines into the clone's `.git/config`, which git uses ahead of the global ones.
			- Among codekiln's ghq repositories, only this garden's `.gitattributes` names the `ableton` and `amxd` filters, so a global definition runs nowhere else. [[Person/codekiln/GitHub/alits]] names its own `amxd-strip` filter.
		- ### Line endings
			- `chezmoi/dot_gitconfig` sets `core.autocrlf = input`, which turns CRLF into LF in a staged file git takes for text. A test device with CRLF in its patcher came back changed. With `-text` on the `.amxd` line, git leaves line endings alone, and the device came back identical. 19 devices on this Mac hold CRLF in their text form, all frozen.
	- ## Tests in Live
		- Run each test on a copy of the [[GitP/A/Session/26/11/25-Wed]] project in a scratch folder outside the garden, except the last.
		- TODO Point Producer Pal back at the User Library.
			- Delete `Presets/MIDI Effects/Max MIDI Effect/Producer_Pal.amxd` and `.amxd_devpath` from the copy and open the Set. Note whether Live reports Producer Pal missing or finds the User Library copy by itself.
				- On [[2026-12-02 Wed]] a fresh clone of the garden, which holds neither file, opened the Set with Producer Pal reported not found. Live used neither the User Library copy nor the primary checkout's copy that the reference's `Path` names: [[Ableton/Live/Experiment/MF-Number-Pad-from-a-Fresh-Clone/Log/26/12/02-Wed]].
			- In a second copy, also edit the uncompressed Set: in Producer Pal's `PatchSlot/MxPatchRef/FileRef`, set `RelativePathType` to 6 and `Path` to the User Library file. Open it, check that Producer Pal answers, save, and check that the saved reference is still type 6.
		- TODO Link a project device to the User Library.
			- Replace the copy's `Producer_Pal.amxd` with `ln -s` to the User Library file. Open the Set and check that Producer Pal loads. Save, and read its `MxPatchRef`: type 3 with the project path, or type 6 with the User Library path.
			- Run Collect All and Save with Files from User Library set to Yes, then `ls -l` the folder: still a link, replaced by a file, or a second copy beside it.
		- TODO Link a User Library device to a scratch folder.
			- Rename the User Library's `MF Number Pad.amxd` to keep it, and link that name to a copy in a scratch folder. Check that the browser still lists it under User Library › Presets › MIDI Effects › Max MIDI Effect. Drag it onto a MIDI track in a new Set, save, and read its `MxPatchRef`: the User Library path or the link's target.
			- Open it with Edit in Max, change a comment, save from Max's File menu, then `ls -l`: whether the User Library entry is still a link, and whether the scratch copy changed.
			- Put the original file back.
		- TODO Delete `.amxd_devpath` from a copy, open and close the Set, and check whether Max writes it again.
		- TODO With the filter installed in the garden, open the 25-Wed Set from the primary checkout and check that MF Number Pad loads from `Presets/`. Save, and check that `git status` shows no change to the device. Then change a comment in the device's text form in a linked worktree, merge it, pull in the primary checkout, and check that Live opens the device with the change.
