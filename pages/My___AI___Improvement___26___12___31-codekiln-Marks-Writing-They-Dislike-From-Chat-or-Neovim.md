logseq-entity:: [[Logseq/Entity/AI/Improvement]]
date:: [[2026-12-31 Thu]]
week:: 2026-W53

- ## Situation
	- Agents write anything I'll read with the `write-for-codekiln` skill from my dotfiles. Its feedback step turns writing I send back into a lesson on a `My/Pref/Writing` page, and [[My/AI/Improvement/26/12/31-Agents-Say-Which-Items-a-Shared-Word-Covers-and-Negate-Only-Likely-Mistakes]] shows what such a lesson looks like: an anonymized before and after.
- ## Complication
	- My reaction to a sentence had nowhere to go. A correction in chat stayed in one transcript, and a sentence I disliked in a file in Neovim had no path at all. On 2026-12-31 I asked, through termicorn, for an easy way to send writing feedback from chat or from documents. Fable first proposed a `writing:mark` task in [codekiln/logseq-encode-garden#975 · design a writing skill that runs before CI](https://github.com/codekiln/logseq-encode-garden/pull/975).
- ## Question
	- How do I mark a passage I dislike, wherever I read it, in a few seconds, and keep it where a later step can learn from it without the text leaving its repository?
- ## Answer
	- When I write `mark: <comment>` in chat, the agent runs `mise run writing:mark` on the passage I mean, with my comment as typed, and replies with the `Marked <link>` line before anything else. In LazyVim I select text, press `<leader>M` and type a one-line comment. Both add a comment to the open `writing-feedback` issue of the repository the passage came from, with my words, the passage, the file or pull request, and the agent that wrote it.
	- The class it fixes: a reaction to writing that is lost because recording it costs more than it's worth in the moment. One task serves every source, and it files only in the passage's own repository, so a private repository's text stays private.
- ## Where it lives
	- [codekiln/dotfiles#1307 · writing:mark: codekiln marks writing they dislike from chat or Neovim](https://github.com/codekiln/dotfiles/issues/1307): the request.
	- [codekiln/dotfiles#1310 · mark writing codekiln dislikes from chat or Neovim](https://github.com/codekiln/dotfiles/pull/1310): adds the task, the `<leader>M` key, the chat step in `write-for-codekiln`, and the `writing-mark` spec.
- ## How it is checked
	- `test/writing-mark.sh` runs the task against a stand-in `gh`: the comment and passage as typed, the origin, the label and issue, a private repository, a passage with no repository, and `--dry-run`. `test/nvim-writing-mark.sh` presses `<leader>M` in a headless Neovim. `test/write-for-codekiln-generation.sh` checks every harness's copy of the skill carries the chat step. The dotfiles' pre-commit hook runs all three.
