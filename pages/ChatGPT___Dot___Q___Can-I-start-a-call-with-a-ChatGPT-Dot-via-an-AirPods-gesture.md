logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[ChatGPT/Pro]]
- # Can I start a call with a [[ChatGPT]] Dot via an AirPods gesture?
	- ## [[AI Answer]]
		- **Short answer:** not directly, but probably through Siri. No AirPods gesture runs a shortcut by itself. Press and hold can be set to activate Siri, and Siri can run a saved shortcut that calls your dot. Nobody has tried this chain on a device yet.
		- ### Documented
			- [[Answer/Official]] from [ChatGPT Dots: channels, iOS widgets and shortcuts](https://learn.chatgpt.com/docs/dots/channels#ios-widgets-and-shortcuts): ChatGPT provides one **Open your dot** action in Apple Shortcuts, with three Mode choices: **Messaging** (the default), **Dictation**, and **Call**, which "Starts a live voice conversation or returns to an active call."
			- The same page gives the steps: create a shortcut, add **Open your dot**, select your dot, choose a Mode, then name and save it. Its example is a shortcut named "Talk to my dot" with Call mode.
			- The same page says "The action opens ChatGPT and requires authentication." It also says you can assign the saved shortcut to the iPhone **Action button** under Settings > Action Button > Shortcut. These features are rolling out with ChatGPT for iOS 1.2026.279 and require dot access.
			- [[Answer/Official]] from [Use controls and gestures with your AirPods](https://support.apple.com/guide/airpods/use-controls-and-gestures-with-your-airpods-devb2c431317/web): on AirPods Pro 1, 2 and 3, pressing the stem plays or pauses, a double press skips to the next track, and a triple press goes back to the previous track. Press and hold can be set either to switch listening modes or to "Activate Siri". Pressing and holding both stems at once starts Live Translation on AirPods Pro 2 and 3. The page lists no gesture that runs a shortcut.
			- [[Answer/Official]] from [Use Siri to run shortcuts with your voice](https://support.apple.com/guide/shortcuts/run-shortcuts-with-siri-apd07c25bb38/ios): "You can ask Siri to run any shortcut in your collection." You activate Siri and say the shortcut's name. Also: "When your device is locked and you run a shortcut that opens an app, Siri asks to unlock your device before continuing."
		- ### Inferred from the documents
			- Set press and hold on one AirPod to **Activate Siri** (Settings > your AirPods > Controls & Gestures). Save a Call-mode **Open your dot** shortcut, then press and hold the stem and say the shortcut's name. Siri should run the shortcut, and the shortcut should start the call.
			- On a locked iPhone, expect Siri to ask you to unlock first. The **Open your dot** action opens ChatGPT, and Apple says Siri asks to unlock before running a shortcut that opens an app. Once you unlock with Face ID or a passcode, the shortcut should go on.
			- A unique, easy-to-say shortcut name helps. If the name matches a standard Siri command, Siri runs the shortcut instead of the command.
		- ### Not yet tested on a device
			- Whether the call starts with the iPhone locked, after you unlock, or only with the phone already unlocked.
			- Whether the call's audio goes to the AirPods without an extra tap.
			- Whether Siri recognizes the shortcut's name reliably over the AirPods microphone.
			- Whether "requires authentication" means signing in to ChatGPT, unlocking the iPhone, or both.
