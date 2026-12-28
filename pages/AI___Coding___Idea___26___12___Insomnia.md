date-created:: [[2026-12-28 Mon]]
see-also:: [[MacOS/How To/Keep a Mac Awake with the Lid Closed]], [[pmset]], [[Design/Q/key-questions-to-answer-before-starting-project]]

- # Insomnia
	- A tiny macOS menu-bar app and CLI with one purpose: make it obvious whether closing the laptop lid puts the Mac to sleep, and make changing that behavior easy.
	- ## Why make it?
		- The existing [[MacOS/How To/Keep a Mac Awake with the Lid Closed]] mise tasks already change and restore the setting. The missing experience is a visible indicator and a consistent interface that a human or a scheduled task can call.
		- An existing utility, [Fermata](https://github.com/iccir/Fermata), directly addresses closed-lid sleep and offers a menu-bar control. [KeepingYouAwake](https://github.com/newmarcel/KeepingYouAwake) addresses preventing sleep more broadly. A new project earns its place only if the small, inspectable SDK and CLI, shared state with the Swift interface, and timed restoration offer useful differences.
	- ## Proposed interface
		- `insomnia status` reports the actual OS state (awake with lid closed, normal sleep, or unknown) and, if set, the expiration of a temporary session.
		- `insomnia on` keeps the Mac awake with the lid closed.
		- `insomnia on --until 07:00` keeps it awake until a clearly displayed deadline. Restore the exact previous setting rather than blindly changing it to a default.
		- `insomnia off` restores normal lid-close sleeping; repeated calls should be safe and status must be checked afterwards.
		- A menu-bar icon toggles the same setting. It reflects observed OS state, including changes made outside the app, never just an internal boolean. Show the deadline and a clear unknown or error state.
	- ## Design constraints
		- Candidate repository: `codekiln/insomnia`, not yet created.
		- A Rust library/SDK and Rust CLI, no third-party Rust dependencies if practical, with a small C ABI usable from a thin, native Swift menu-bar app. Use platform frameworks where required.
		- Evaluate the existing narrow `pmset` workflow before selecting a privilege mechanism; do not assume a supported API or add broad administrator permissions. Validate behavior on battery and AC on supported macOS versions. Failed reads and writes must be visible rather than reported as success.
		- Expiration must work without network access or a running UI, survive app exit and account for sleep/reboot/clock changes. Prevent an expired session from restoring over a newer user decision. Test repeated enable/disable, off before deadline, prior state already enabled, and failed restoration.
		- Warn that the closed laptop may continue to generate heat and drain battery. Avoid operating inside a closed bag or against bedding.
	- ## Identity and appearance
		- A memorable simple two-state icon: a laptop outline with a crescent moon at the lid, switching between visible awake and asleep states. Keep high contrast in monochrome menu-bar use; a separate accent color can make the full app icon distinctive. The icon alone must never misstate the real OS setting.
	- ## First prototype decision
		- Use [[Design/Q/key-questions-to-answer-before-starting-project]] to compare adopting Fermata, extending the existing mise tasks, and prototyping Insomnia. The smallest useful experiment is a status command and read-only status icon that agree with the existing task under real lid-close conditions. Then add reversible controls and timed restoration only if the prototype earns the maintenance cost.
