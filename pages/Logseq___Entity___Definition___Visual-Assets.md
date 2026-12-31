logseq-entity:: [[Logseq/Entity/Concept]]
see-also:: [[Logseq/Entity/Definition]], [[Logseq/Entity/Asset]], [[Design/Pattern]]

- # Visual Assets in Entity Definitions
	- An entity definition may describe how instances look as well as what they contain. The definition is the shared source for the meaning and style of a visual role, such as a namespace icon, a map marker or an illustrative header. A page need not contain an image to be a valid entity.
	- ## What the definition describes
		- **Role and meaning:** what the image represents, what distinguishes it from another entity type, and where it appears. A decoration does not communicate information solely through its color, shape or movement.
		- **Style:** a linked garden-wide style guide, applicable constraints such as palette and texture, examples of approved work, and a short reusable image prompt when generation is useful. Keep scene content and each instance’s identity separate from style references.
		- **File roles:** a original image and distinct derivatives for their actual uses, such as small icon, normal illustration and high-resolution image. The same role has one authoritative file; reuse it rather than creating a fresh variant on each page.
		- **Fallback:** an accessible text name or ordinary icon when an image is absent, unavailable or inappropriate. A small image should stay legible without loading the largest raster.
	- ## How files relate to pages
		- A concrete file is an instance of [[Logseq/Entity/Asset]] and follows that definition's namespace and filename mapping. Link the visual source and each size or format from the owning entity page or a shared asset owner. Include alternative text that states the intended meaning.
		- Record the generation or editing tool, model and version when known, prompt or source description, source references and their permitted use, and the date or revision. Keep editable originals and record which approved original a derivative came from. Respect licenses and access restrictions; do not publish private source images or prompts that disclose private information.
		- Keep raster sources when texture, watercolor, or pencil marks matter. Use a vector version only when its appearance survives the conversion, or draw a distinct simplified icon for small sizes. A traced derivative is not a replacement for the original.
	- ## Example
		- A garden defines a fruit-tree icon for pages about orchards. The definition names the subject, points to the shared illustration style and identifies small and large roles. The accepted original sits with its file page under the type's namespace; each orchard page refers to that image by default. A page about one orchard can opt in to a distinct illustration, with the same style and accessible text name.
	- ## Creation and review
		- The definition can specify an optional visual capability, without prescribing a model provider or command. A person or a capable agent may generate an image when asked or when a garden has opted in to that particular generation task. Ordinary tending, text updates and harvesting references do not require new images.
		- Check the approved style guide before generating. Review the visual role, composition, subject accuracy, consistency and small-size legibility against approved examples. Keep earlier accepted versions and let a person approve a new visual style before it replaces the existing one.
		- Check the image on a phone and desktop, with suitable alternatives for assistive technology and the missing-file case. Honor preferences for reduced motion and provide static alternatives; animation does not carry essential information by itself.
	- ## Related practice
		- [[Design/Report/26/12/LangChain-Design-Agent-and-a-Reusable-Visual-Design-Skill]] describes a design agent with a shared brand pack, source material, asset requirements and repeatable review.
		- [[My/AI/Rule/Walk-Through-It-as-the-Recipient-Before-and-After-Building]] describes how to review the result from a reader’s side.
		- [W3C WAI: Images Tutorial](https://www.w3.org/WAI/tutorials/images/) and [WCAG 2.2: Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) describe accessibility practices.
