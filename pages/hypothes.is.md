logseq-entity:: [[Logseq/Entity/Software/Project]]
see-also:: [[W3C/Web-Annotation-Data-Model]]

- # [Hypothesis](https://web.hypothes.is/)
	- Repositories: [hypothesis/h](https://github.com/hypothesis/h), the server, 3196 [[GitHub/Star]]s on [[2026-12-18 Fri]], and [hypothesis/client](https://github.com/hypothesis/client), the annotator that runs in the page.
	- A nonprofit's open-source tool for annotating web pages and PDFs, with public, group and private comments.
	- The client saves each annotation's place with the [[W3C/Web-Annotation-Data-Model]] selectors and, when the page has changed, finds the quote again with an approximate string match, in [`src/annotator/anchoring/`](https://github.com/hypothesis/client/tree/main/src/annotator/anchoring).
	- The server is written in [[Python]].
