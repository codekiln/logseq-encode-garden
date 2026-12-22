see-also:: [[My/Pref/Dev/Naming/Development-Asset]], [[My/Pref/Dev/Tool/Dotfiles]], [[My/Principle/Balance/Risk vs Reward/wrt Privacy - Make Things As Public As They Can Be]]

- I want the names of my machines and my accounts on them to carry no personal identifiers. Those names leak into places I share: shell prompts, logs, screenshots, commit metadata, config files and this public garden.
- # Names this covers
	- Every name a machine goes by: its hostname, its computer name, its local host name (the `.local` name on the network) and any name a tool shows for it.
	- Every account name on a machine: the login username, the home folder named after it, and the full name the account displays.
- # What counts as a personal identifier
	- My real name, or any part of it, such as a first name, a last name or initials.
	- An employer, a school or a client, including its name, initials or domain.
	- Any other detail that points at me as a person, such as an email address, a phone number, a birth date or a home location.
	- A name chosen for the machine itself, with no link to me, is fine. So is the `codekiln` handle, which is already public.
- # The chosen machine name
	- Each machine has a chosen name in my [[My/Repo/GitHub/codekiln/dotfiles]], kept uncommitted in the machine's local dotfiles config. I want my scripts, tools and AI agents to call a machine by that chosen name, and the dotfiles key each machine's profile on it, not on the hostname.
	- I plan to rename the machines whose names still carry personal identifiers. Until then, the hostname may be one of them, so nothing written for others quotes it.
