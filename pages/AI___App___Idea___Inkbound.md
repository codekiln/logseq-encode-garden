tags:: [[Idea/My]], [[AI/Voice]], [[Game Design]]
related-ideas:: [[Wireframe]], [[Person/Maggie Appleton/Garden]], [[Albion House]], [[Killbox]]

- ## Inkbound: a design notebook for Killbox
	- I want to make games with Joel again. For Killbox, I want to start with the kind of handwritten book you might find in Myst, full of clues, UI sketches, maps, and little bits of legend. The book could be worth exploring on its own. Only later would I hand it to an architecture agent to add implementation notes and use the book as a seed for the game.
	- AI gets to a finished-looking thing so quickly that I don't get to spend time with the bones of it. Balsamiq gave us a way to decide how a screen should work before talking about fonts. I want that constraint for worldbuilding too: ink on paper, margin notes, visible revisions, and room to leave something unfinished.
- ## The loop I want on my phone
	- Open a page. Draw a loose outline with my finger. Talk about what ought to go inside it. Edit the transcript if needed, and ask for one rough draft in that region. The rest of the page stays put.
	- Keep it, try again in the same spot, or erase it. Trying again shouldn't overwrite the version I liked. I want an easy way to go back or look at two candidates side by side.
	- Save what I keep. A page might contain something I drew, something I dictated, and something a model made. Keep the difference visible without putting labels all over the paper.
- ## Why the culling interface matters
	- As a photographer I might start with 2,000 frames, get down to 500, and publish 12. Lightroom Classic can help me do that, and I still hate using it. The valuable part is that I develop an eye by looking, comparing, and choosing. I don't want a model to take that part away.
	- One candidate at a time by default. Previous/next, keep, erase, and compare should be easy to reach with one thumb. No batch-generation dashboard until there is a reason for one.
	- My hunch about talking to AI: rambling brings the parts of its latent space that are parallel to my own thinking closer, until the two of us can communicate with less explanation. That's a metaphor, not a technical claim. The UI should let me talk that way without treating the entire transcript as a spec.
- ## First experiment
	- Make one Killbox lore page with Joel. Draw a region for a rough doorway illustration and another for a note in the margin. Dictate, revise one candidate, keep one, and erase a region without changing its neighbor. Reopen the page and check that what's left matches what we meant to keep.
	- [[Astra 6.3]] and the AI Daily Brief episode prompted this idea; the compression thread came through Dwarkesh and 3Blue1Brown. The exact episode/video references aren't verified here.
	- Later: link leaves into a visual garden, export pages and selected assets with provenance, then let an architecture agent annotate a separate layer. No automatic path from a draft sketch to a shipping asset.
- ## Implementation boundary
	- Start with a private ChatGPT Site to test the feel. Browser dictation, a mask and a per-region candidate history are sufficient to test the interaction. Live image generation is separate from dictation and needs a backend provider.
	- A Worker can wrap each provider behind the same generation interface. Apply the mask again when rendering; don't rely on the model to honor the boundary. Store pages and decisions in D1 and images in R2 when the notebook needs to travel across devices or be co-edited.
	- [Private Albion House repository](https://github.com/albion-house/inkbound)
	- [Private Inkbound Site](https://inkbound-design-book.wearilyopposite.chatgpt.site). Prototype status: local procedural samples and image import; real generation needs a provider key and budget. The browser saves the notebook locally; Joel does not have access to the Site yet.
