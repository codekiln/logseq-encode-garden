logseq-entity:: [[Logseq/Entity/Software/Project]]

- # [Microsoft DSC](https://github.com/PowerShell/DSC)
	- Microsoft's Desired State Configuration, version 3: one command, `dsc`, that reads a configuration document of resource instances and gets, tests or sets each one. It "runs on Linux, macOS, and Windows without any external dependencies" and is installed by unpacking a release onto PATH.
	- **Resources** — a resource is any command-line program described by a JSON manifest; it implements get, and optionally test, set, delete and export. Test reports whether an instance is in the desired state and which properties differ; a resource with no test gets a synthetic one, "a strict case-insensitive comparison of the desired and actual values" ([resources overview](https://learn.microsoft.com/en-us/powershell/dsc/concepts/resources/overview?view=dsc-3.0)).
	- **What-if** — `dsc config set --what-if` reports what set would change without changing it ([config set](https://learn.microsoft.com/en-us/powershell/dsc/reference/cli/config/set?view=dsc-3.0)).
	- The repository ships `apt` and `brew` resources beside Windows ones such as the registry; no pacman resource ([resources folder](https://github.com/PowerShell/DSC/tree/main/resources)).
