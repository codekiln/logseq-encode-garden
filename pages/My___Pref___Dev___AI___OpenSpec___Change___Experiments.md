## Put experimental prototypes in an `experiments/` folder
	- when a change warrants a throwaway or comparative prototype, put it in an `experiments/` folder inside the change directory
	- it archives with the rest of the proposal when the change is archived — no separate cleanup step
	- each individual experiment gets its own named subfolder under `experiments/` (e.g. `experiments/hierarchical-help-sample-cli/`), not loose files directly in `experiments/`
	- a `README.md` in that subfolder should say what the prototype is for and how to run it
	- ### What [[OpenSpec]] says
		- Read at [7413e41 docs(lifecycle): guide to running custom checks with lifecycle actions](https://github.com/Fission-AI/OpenSpec/commit/7413e4142d8e1639f03dd718f654b771cc2b874d).
		- Archiving moves the change folder to `changes/archive/` with a date prefix and keeps all its contents. ([docs/concepts.md:549-551](https://github.com/Fission-AI/OpenSpec/blob/7413e4142d8e1639f03dd718f654b771cc2b874d/docs/concepts.md#L549-L551)) The archive code moves the whole directory. ([src/core/archive.ts:712](https://github.com/Fission-AI/OpenSpec/blob/7413e4142d8e1639f03dd718f654b771cc2b874d/src/core/archive.ts#L712))