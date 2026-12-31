logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- An agent in another harness, such as Codex, reaches a [[Claude Code]] agent with `mise run msg:send <name>`, which leaves a file in that name's inbox. The Claude agent hears it only while its listener, `~/.config/mise/tasks/msg/wait <name>`, runs as a background command. The listener exits each time it prints what is waiting, Claude Code wakes the agent with the messages, and the agent's first prompt tells it to start the listener again each time.
- ## Complication
	- On [[2026-12-31 Thu]] a Claude manager started its listener at 11:21 in the middle of a turn. Two messages were already waiting, so the listener printed them and exited in the same second. The manager acted on them and ended its turn at 11:23 without starting the next listener. By 13:30, 15 messages waited for it, and `msg:list` showed its name as registered, the same as a name that was listening. I wrote on the issue: "registered does not mean listening", and asked to fix why the manager doesn't re-arm rather than waking it or re-sending.
- ## Question
	- How does a Claude agent keep listening for messages, whenever its listener stops and however busy the agent is when it does?
- ## Answer
	- At the end of every turn, a stop hook checks whether the session's registered name has a listener running. When it has none, the hook stops the turn from ending, once, and tells the agent the exact line to run and how many messages wait. The agent starts the listener before it goes idle.
	- The listener now records itself while it waits and writes down why it stopped and when, such as "delivered 3 messages" or "killed by SIGTERM", without any message text. `mise run msg:list` shows each Claude name's listener or says it has none, and `mise run msg:list --unheard` names each session with messages waiting and no listener.
	- The launcher checks that a new Claude agent's listener starts, and says in the agent's work log whether it did.
	- The class it fixes: a step an agent must remember to repeat at the end of each turn, which one slip skips with no sign. Checking it at the end of the turn replaces the memory with a check, per [[My/AI/Rule/Rules-Start-Dynamic-and-Latch-Static]].
- ## Where it lives
	- [codekiln/dotfiles#1301 · Re-arm a Claude agent's msg:wait listener when its turn ends](https://github.com/codekiln/dotfiles/pull/1301): the listener record and log, `msg:list --unheard`, the stop hook and the launcher's check.
	- [codekiln/dotfiles#775 · msg:wait gives no sign when a listener never reaches its wait](https://github.com/codekiln/dotfiles/issues/775): the issue and my comment on what happened.
- ## How it is checked
	- `test/cross-harness-messaging.sh` in my dotfiles ends a turn with no listener and checks the hook stops it once, queues three messages, restarts the listener, sends a message between two listeners, and checks every message arrives once, none is lost and no listener is left running.
	- `test/tmux-ai-lazyvim-work-log.sh` launches one agent that never starts its listener and one that does, and checks the work log says which.
