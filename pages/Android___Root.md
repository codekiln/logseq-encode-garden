logseq-entity:: [[Logseq/Entity/Term]]

- # Root on Android
	- Running as the Linux superuser, uid 0, on an [[Android]] device. Ordinary apps and the [[Android/ADB]] shell run as unprivileged users inside Android's sandbox, and root steps outside it ([Android kernel security](https://source.android.com/docs/security/overview/kernel-security)).
	- Many cheap photo frames ship a `su` binary, so `adb shell su -c id` already returns uid 0. Others need a boot-image patch first.
	- Root is needed to read the raw flash for a backup over ADB, or to write system partitions, such as replacing [[Android/WebView]]. Installing an app and choosing it as [[Android/Home-App]] don't need it.
	- Why it matters on a frame: [[Frameo/Explanation/How-a-Frameo-Frame-Becomes-a-Dashboard-Without-Replacing-Android]].
