logseq-entity:: [[Logseq/Entity/YouTube]]
created-by:: [[Person/Grant-Sanderson]]
date-created:: [[2026-11-17 Tue]]
logseq-created-time-year:: [[20/2/6]]
readwise-link:: https://read.readwise.io/read/01m8180p14088y5a6qmb6vdrx5

- # [This algorithm changed how I think about compression — 3Blue1Brown](https://www.youtube.com/watch?v=qbsb9DpdZ6s)
	- Part 3 of the trilogy [[Person/Grant-Sanderson]] titles Compression is Intelligence; YouTube lists it as "Information theory, part 3". It shows how arithmetic coding turns a language model's predictions into a compressor that gets under one bit per character, and argues that compression and prediction are two sides of the same coin.
	- ## [[Video]]
		- {{video https://www.youtube.com/watch?v=qbsb9DpdZ6s}}
			- ### Highlights
				- {{youtube-timestamp 0}}
					- > This animation is previewing an algorithm that can compress large pieces of text down to less than just one bit per character, which is kind of mind-boggling if you think about it. There's actually an open cash prize for text compression (it's known as the Hutter prize) available to anyone who can beat the current best record for compressing a gigabyte of Wikipedia as small as possible.
				- {{youtube-timestamp 1381}}
					- > This first encoding comes from NanoGPT, a small 3.7 million parameter toy model that we've been using throughout this video for the sake of illustrations. It uses 254 bits in total, which averages to around 2 bits per character, which is double what Claude Shannon estimated should be possible. And I want to draw your attention specifically to the last two words. The thing is, if you have a background in math and its history, those last two words are highly predictable. Now, by contrast, this is what the encoding looks like using "Qwen," an open source model with half a billion parameters. Notice how those last two words now only cost 5 bits, and the overall average is less than 1 bit per character.
				- {{youtube-timestamp 1551}}
					- > The idea, as I've shown it so far, dates back at least to 1960 with some unpublished work by Peter Elias, but it wasn't made practical until 1976. When Jorma Rissanen and Richard Pascoe independently developed a workable version, one that avoids a need for ever-growing numerical precision, giving what's known today as an arithmetic coding.
				- {{youtube-timestamp 1642}}
					- > But this is part three in a trilogy that I gave the title, Compression is Intelligence. Now this phrase is something that's hard to analyze rigorously—intelligence is very ill defined, lots of people will disagree about what precisely it means. I think the better way to engage with it is to treat it like a proposed definition of intelligence.
				- {{youtube-timestamp 1742}}
					- > compression and prediction are really two sides of the same coin, and prediction, in turn, seems a lot more clearly related to intelligence. Arithmetic codes show one half of this equivalence; specifically, they offer a nearly perfect way to turn an arbitrary predictor into a compressor.
				- {{youtube-timestamp 1800}}
					- > So, in the sense that predictors can be turned into compressors and vice versa, compression and prediction really are equivalent. And, insofar as good prediction seems to require having a coherent model of what's really going on, this hints at the idea that compression ratios may be a good proxy for intelligence.
				- {{youtube-timestamp 1818}}
					- > This also ties to an influential theory in modern neuroscience known as predictive processing: it posits that the brain is continuously generating top-down predictions for sensory signals. And then what gets passed back up from the sensory organs is not the full information of what they received, it's just the error between the prediction and the sensed reality.
				- {{youtube-timestamp 1955}}
					- > When you measure things this way, it means a small model, with equivalent predictive capacity to a larger one, would count as better compression. And this, at the very least, rhymes with the idea that a clearer understanding uses a smaller number of general principles, instead of a large number of memorized facts.
				- {{youtube-timestamp 1980}}
					- > A third aspect of what I think I mean when I use the word intelligence is an ability to learn new things quickly. The smartest people I know are able to dive into a new field with relative ease.
				- {{youtube-timestamp 2000}}
					- > even if you measure things the way the Hutter Prize does, where you include the size of the decoder program, nothing about that final compression size depends on how long it took to train that underlying model in the first place.
				- {{youtube-timestamp 2074}}
					- > As long as all of the updates are deterministic, the way that the model would get updated on the receiving side would be an identical replay of the way that it was updated during encoding. This is important because the predictions at each step have to stay identical.
