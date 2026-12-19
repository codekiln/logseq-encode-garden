logseq-entity:: [[Logseq/Entity/Term]]

- # Android WebView
	- The system component that lets an [[Android]] app show web pages inside itself, built on Chromium and updated separately from the app ([official docs](https://developer.android.com/develop/ui/views/layout/webapps/webview)).
	- A kiosk app that shows a web dashboard renders it with the device's WebView, so an old WebView, such as version 61 or 74 on some photo frames, can break modern CSS. `adb shell dumpsys webviewupdate` shows the version.
	- Why the version matters on a frame: [[Frameo/Explanation/How-a-Frameo-Frame-Becomes-a-Dashboard-Without-Replacing-Android]].
