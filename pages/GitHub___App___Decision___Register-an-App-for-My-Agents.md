logseq-entity:: [[Logseq/Entity/Decision/Human]]
status:: open
datetime-last-updated-by-ai:: 2026-12-31 16:29 EST
asked-by:: `ghi-84-agent-github-identity`, for `dotfiles-manager`
requesting-agent-signature:: `AI(harness="Claude Code", model="claude-opus-5-5", search="Register-an-App-for-My-Agents")`
date:: [[2026-12-31 Thu]]
see-also:: [[GitHub/App]], [[GitHub/Machine-Account]], [[fnox/Golden Path]], [[1Password]]

- # Should I register a GitHub App for my agents and install it on dotfiles-history?
- ## Situation
	- Since the agent identity proposal was first written on 2026-10-02, 800 commits landed on my dotfiles' `main`, nearly all of them agent work, and every one of them, with every agent pull request and comment, carries my own GitHub login.
	- GitHub won't let a pull request's author approve it: "Pull request authors cannot approve their own pull requests." ([Approving a pull request with required reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/approving-a-pull-request-with-required-reviews), read 2026-12-31). So I can't approve my agents' work with the review button, and the script that learns from my review comments has to guess which comments are mine.
	- [codekiln/dotfiles#102 · automatic GitHub identity for coding agents](https://github.com/codekiln/dotfiles/pull/102) now proposes that each agent started in a listed repository gets one-hour tokens from a GitHub App I own, and that every other agent keeps my identity. It was refreshed today against `main`: [design.md](https://github.com/codekiln/dotfiles/blob/codex/90-agent-github-identity/openspec/changes/agent-github-identity/design.md).
- ## Complication
	- Nothing can be built or tried until an App exists, and creating one, installing it and holding its private key are credential steps only I can take. The agent working on [codekiln/dotfiles#84 · Give agents their own GitHub identity](https://github.com/codekiln/dotfiles/issues/84) created no account, App, token or credential.
	- The old plan, a `codekiln-bot` account with a fine-grained token, doesn't work on my repositories: GitHub lists "Using fine-grained personal access token to contribute to repositories where the user is an outside or repository collaborator" among what those tokens can't do ([Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens), read 2026-12-31).
	- The old plan also waited on me to run a 1Password experiment by hand. It no longer does: with fnox's encrypted cache, an agent starting in a new tmux pane never calls `op`. [experiments/secret-store-fresh-pane-reads](https://github.com/codekiln/dotfiles/tree/codex/90-agent-github-identity/openspec/changes/agent-github-identity/experiments/secret-store-fresh-pane-reads) showed that with a dummy secret in a new session, a new window, a respawned pane and with no terminal. I approve 1Password once per machine when the cache is filled, and again when the key is rotated.
- ## Question
	- Do I register a GitHub App on my account for my agents, install it only on `codekiln/dotfiles-history`, and store its private key in 1Password?
- ## Recommendation
	- Register the App. It reaches only the repositories I install it on, with only the permissions I tick, and each token it mints lasts one hour. A machine account would be a second account to keep, with a classic token that reaches every repository it's invited to and can be set never to expire.
	- Start with `codekiln/dotfiles-history`. It is private, has no GitHub Actions workflows or Pages site, and deploys nothing, so the App needs three permissions there, and a mistake costs a line of history. `codekiln/dotfiles` comes next, once I have approved one agent pull request in the pilot.
- ## Options
	- **Register a GitHub App (recommended).**
		- Gains: per-repository install and per-permission choice; one-hour tokens; comments labeled as a bot; no second account, password or email to keep.
		- Costs: about fifteen minutes of clicks below; the private key doesn't expire until I delete it, and any process running as me can read it from the fnox cache. Its reach is the App's three permissions on `dotfiles-history`.
		- Steps:
			- Open [Register new GitHub App](https://github.com/settings/apps/new).
			- **GitHub App name:** any free name, such as `codekiln-agents`. Commits and comments will show as `<name>[bot]`.
			- **Homepage URL:** `https://github.com/codekiln/dotfiles`.
			- **Webhook:** untick **Active**.
			- **Repository permissions:** Contents **Read and write**, Pull requests **Read and write**. Metadata **Read-only** is set by itself. Leave every other permission at **No access**.
			- **Where can this GitHub App be installed?** **Only on this account**. Then **Create GitHub App**.
			- On the App's page, note the **App ID**. Under **Private keys**, **Generate a private key**; the browser downloads a `.pem` file.
			- Store the `.pem` file in 1Password, in a new item in my Private vault, then delete the downloaded file.
			- **Install App** in the side bar → **Install** on codekiln → **Only select repositories** → `codekiln/dotfiles-history` → **Install**.
			- Reply here with the App ID, the App's name and the item's `op://` reference. None of the three is secret.
		- Reply: `app`
	- **Create a machine account, `codekiln-bot`.**
		- Gains: an ordinary user, which some tools understand better than an App.
		- Costs: a second account with its own email, password and two-factor setup, which I answer for under GitHub's Terms ("no more than one free machine account", [GitHub Terms of Service](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service)); a classic token with the `repo` scope; as a collaborator on my repositories it can merge and change most settings.
		- Reply: `bot`
	- **Wait.**
		- The proposal merges as it is and nothing is built; agents keep my identity.
		- Reply: `later`
- ## Evidence
	- The comparison table with a citation for each row: [design.md, "Who acts as the agent: a GitHub App"](https://github.com/codekiln/dotfiles/blob/codex/90-agent-github-identity/openspec/changes/agent-github-identity/design.md).
	- What the agent does after `app`: build `agent-github-launch` and its token helper in the pull request that implements the change, tell me before `fnox sync` reads the key from 1Password on each machine, then start one agent in `dotfiles-history` that opens a pull request for me to approve: [tasks.md](https://github.com/codekiln/dotfiles/blob/codex/90-agent-github-identity/openspec/changes/agent-github-identity/tasks.md).
	- Installation tokens: "The installation access token will expire after 1 hour." ([Generating an installation access token](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app), read 2026-12-31).
	- Collaborators on a personal repository: "Collaborators can't have read-only access to repositories owned by a personal account." ([Permission levels for a personal account repository](https://docs.github.com/en/account-and-profile/reference/permission-levels-for-a-personal-account-repository), read 2026-12-31).
- ## My Decision
	- **Choice:**
	- **Reason:**
- ## Outcome
	-
