logseq-entity:: [[Logseq/Entity/Standard]]
see-also:: [[W3C]], [[hypothes.is]]

- # [Web Annotation Data Model](https://www.w3.org/TR/annotation-model/)
	- A [[W3C]] Recommendation from 2017-02-23 for describing an annotation as a body attached to a target, serialized as JSON-LD.
	- A target can carry selectors that find the annotated part of a document. A [TextQuoteSelector](https://www.w3.org/TR/annotation-model/#text-quote-selector) stores the quoted text with some text before and after it. A [TextPositionSelector](https://www.w3.org/TR/annotation-model/#text-position-selector) stores the start and end character offsets. An annotation can carry both, so a client can fall back to the quote when the offsets no longer fit.
	- Companion Recommendations: the [Web Annotation Vocabulary](https://www.w3.org/TR/annotation-vocab/) and the [Web Annotation Protocol](https://www.w3.org/TR/annotation-protocol/).
	- Implementations: [[hypothes.is]].
