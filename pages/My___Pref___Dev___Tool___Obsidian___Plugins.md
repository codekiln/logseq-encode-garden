see-also:: [[My/Pref/Dev/Tool/Obsidian/Plugins/One-Install-Task-for-Every-Garden]], [[My/Pref/Dev/Tool/Obsidian/Plugins in Git]]

- The [[Obsidian]] community plugins my gardens turn on. Entity pages: [[Obsidian/Plugin/Folder Notes]], [[Obsidian/Plugin/obsidian-git]], [[Obsidian/Plugin/Easy Copy]], [[Obsidian/Plugin/nested-properties]].
- My dotfiles' `obsidian:plugins:install` task reads the `json` code block below and installs each plugin into `~/.local/share/obsidian/plugins/<id>/`. Each entry has the plugin's id in Obsidian's registry, its GitHub repository, what it does in my gardens, and which gardens turn it on.
	- ~~~json
	  [
	    {
	      "id": "folder-notes",
	      "repo": "lostpaul/obsidian-folder-notes",
	      "purpose": "Opens the note named after a folder when you click the folder, for the Folder/Folder.md folder-note layout",
	      "gardens": ["work notebook", "team AI garden", "application docs garden", "hackathon starter garden"]
	    },
	    {
	      "id": "obsidian-git",
	      "repo": "vinzent03/obsidian-git",
	      "purpose": "Pulls, commits and pushes the garden from inside Obsidian",
	      "gardens": ["work notebook", "application docs garden", "hackathon starter garden"]
	    },
	    {
	      "id": "easy-copy",
	      "repo": "moyf/easy-copy",
	      "purpose": "Copies a link to the heading or block under the cursor, or the text inside inline code or bold",
	      "gardens": ["work notebook", "application docs garden", "hackathon starter garden"]
	    },
	    {
	      "id": "nested-properties",
	      "repo": "mnaoumov/obsidian-nested-properties",
	      "purpose": "Shows and edits nested YAML frontmatter in the Properties panel",
	      "gardens": ["team AI garden"]
	    }
	  ]
	  ~~~
