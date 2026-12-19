see-also:: [[My/Principle/Simplify/Fewer and Deeper]], [[My/Principle/Simplify/Create Uniform Interfaces]]

- # [[Software/Engineering/Principle/DRY]]
	- ## Definition
		- "Every piece of knowledge must have a single, unambiguous, authoritative representation within a system." Andrew Hunt and David Thomas, *The Pragmatic Programmer* (Addison-Wesley, 1999), in the section "The Evils of Duplication"; it is Topic 9, "DRY—The Evils of Duplication", in the 20th anniversary edition (2019).
		- The unit is a piece of knowledge, not a line of code. Two files that look different can still hold the same knowledge twice, and two that look alike may hold different knowledge. So the check is: what does this change know, and where else in the system is that already known?
	- ## Worked example: six ways to handle Omarchy's configs
		- My dotfiles handled the configs [[Omarchy]] ships in six different ways, added across three pull requests in five days: replace Omarchy's file and keep a `.omarchy` copy, keep a `.before-dotfiles` copy, leave the file out and copy Omarchy's in once, write the whole file, leave it alone, and source Omarchy's file from my own. The full account is [[Omarchy/Incident/26/12/Dotfiles-Handle-Omarchy-Configs-Six-Ways]].
		- The piece of knowledge is "how my settings sit on top of a config another system ships". Six techniques are six representations of it, so DRY was broken even though no line of code was copied. The design that started it cited DRY, but only for which files Omarchy receives, not for how each file is handled.
		- The fix keeps that knowledge in one place: one shared chezmoi template that adds the include line, one data file that says how each Omarchy config is handled, and a test that fails when a config is handled any other way. See `openspec/specs/omarchy-config-layering` in my [[My/Dotfiles]].
		- The same fix applies [[My/Principle/Simplify/Create Uniform Interfaces]]: every layered program has the same two files and the same template call, so a reader learns the shape once.
		- How to apply it: before adding a way to do something, search the repo for how it already solves the same problem, then reuse that way or name the one the change replaces.
