see-also:: [[My/Pref/Dev/Tool/Obsidian/Plugins in Git]], [[My/Pref/Dev/Tool/Obsidian/Plugins]], [[My/Pref/Dev/mise/Tasks]]

- Each of my [[Obsidian]] gardens declares in git the community plugins it depends on. It commits `.obsidian/community-plugins.json` and ignores the `.obsidian/plugins/` folder, as [[My/Pref/Dev/Tool/Obsidian/Plugins in Git]] describes.
- Every garden installs its plugins with the same task.
	- The task is `garden:obsidian:plugins:install`, a [[mise/Task/File]] at `mise-tasks/garden/obsidian/plugins/install`.
	- The file is the same in every garden. A fix made in one garden is copied to the others.
	- It installs the newest release of each listed plugin that is at least five days old, and leaves each plugin's `data.json` alone.
	- It runs on its own with mise and [[uv]], on macOS, Linux and Windows. A teammate who opens a garden without my dotfiles runs it the way I do.
- On my computers, each plugin has one copy.
	- My dotfiles install the plugins listed on [[My/Pref/Dev/Tool/Obsidian/Plugins]] into one shared folder, `~/.local/share/obsidian/plugins/<id>/`.
	- When that folder exists, the garden task installs into it, then links the plugin's `manifest.json`, `main.js` and `styles.css` in each garden to the shared copy.
	- Each garden keeps its own `data.json` beside the links, so a plugin's settings in one garden stay out of the others.
	- The links live in each garden's ignored `.obsidian/plugins/` folder, so git never sees them.
- To turn a plugin on in a garden, add its id to that garden's `community-plugins.json` and to [[My/Pref/Dev/Tool/Obsidian/Plugins]], then run the task.
