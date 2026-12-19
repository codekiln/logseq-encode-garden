logseq-entity:: [[Logseq/Entity/Term]]

- # Android Home app
	- The app [[Android]] opens at boot and when Home is pressed, also called the launcher. Any app with an activity in the `CATEGORY_HOME` intent category can be chosen as Home ([official docs](https://developer.android.com/reference/android/content/Intent#CATEGORY_HOME)).
	- A kiosk app is a Home app that shows one thing full screen, such as a web dashboard, and keeps the user in it. The Home HQ app in [[Person/Wes-Bos/GitHub/photo-frame-dashboard]] and the FrameOS Frame app for [[FrameOS]] both work this way.
	- Set over [[Android/ADB]] with `cmd package set-home-activity <package>/<activity>`.
	- How it turns a photo frame into a dashboard: [[Frameo/Explanation/How-a-Frameo-Frame-Becomes-a-Dashboard-Without-Replacing-Android]].
