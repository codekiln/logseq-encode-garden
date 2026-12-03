see-also:: [[OpenSpec/Change/Experiments]]

## Put experimental prototypes in an `experiments/` folder
	- when a change warrants a throwaway or comparative prototype, put it in an `experiments/` folder inside the change directory
	- it archives with the rest of the proposal when the change is archived — no separate cleanup step
	- each individual experiment gets its own named subfolder under `experiments/` (e.g. `experiments/hierarchical-help-sample-cli/`), not loose files directly in `experiments/`
	- a `README.md` in that subfolder should say what the prototype is for and how to run it