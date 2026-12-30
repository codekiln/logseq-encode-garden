logseq-entity:: [[Logseq/Entity/Frontmatter/Definition]]

- # `publication-form::` — the forms a publication takes
	- On a [[Logseq/Entity/Publication]] page, lists every form in which the title publishes its installments.
	- ## Values
		- One or more comma-separated links, from this list:
			- [[Blog]] — posts with their own pages on the web.
			- [[Newsletter]] — installments sent by email to subscribers.
			- [[Podcast]] — audio or video episodes in a feed.
			- [[Magazine]] — articles gathered into dated or numbered issues.
			- [[Newspaper]] — daily or weekly news reporting.
			- [[Scholarly-Journal]] — peer-reviewed papers gathered into volumes and issues.
		- A title in several forms lists each, as `publication-form:: [[Blog]], [[Newsletter]]` for a newsletter whose every post is also a web page.
		- A form that the title no longer publishes stays listed when the garden holds installments in it.
	- ## Example
		- On [[LangChain/Blog]], `publication-form:: [[Blog]]`.
		- *One Useful Thing*, a newsletter whose posts are also web pages, takes `publication-form:: [[Blog]], [[Newsletter]]`.
