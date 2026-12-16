see-also:: [[My/Pref/Dev/Tool/Secrets]], [[My/Pref/Dev/Tool/Secrets/fnox]], [[1Password]]

- Before you run anything that can ask me to approve 1Password access with Touch ID, tell me in the conversation first:
	- which agent is asking
	- which 1Password item or secret it will read
	- what the command does with it, and why that's reasonable
- That covers `op`, `fnox exec`, and any task that calls them, such as the DVC push, fetch and offload tasks.
- Then run the command yourself, in the foreground, so the prompt appears right after your message. My Touch ID is my yes; don't ask me for a separate go, and don't hand me the command to run, per [[My/AI/Rule/Hand-Me-One-Command-to-Run]].
- The prompt only names the app asking, such as tmux, so without your message I can't tell which agent wants which secret.
