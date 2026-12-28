logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Frameo/Explanation/How-a-Frameo-Frame-Becomes-a-Dashboard-Without-Replacing-Android]], [[Superscreen/Report/26/12/Hackable-Wall-Mountable-Touchscreen-Photo-Frames-Under-90-Dollars]]

- # What is a good mental model for what it means to customize photo frames like the Aluratek?
	- ## [[AI Answer]]
		- **Short answer:** an [[Android]]-based frame such as the [[Aluratek/ACKWS10F]] is a small Android tablet, and the factory photo software is one app on it. Customizing it means climbing a ladder of three levels. Each level changes more of the device, and each is harder to undo than the one before.
		- ### The three levels
			- **Level 1: add an app.** Install an ordinary app next to the photo app. The tablet keeps booting into the vendor's photo software, and the new app is something you open. Over [[Android/ADB]], `adb install path_to_apk` puts an APK on a connected device[^1]. Many frames have no app store, so this is a sideload. It needs ADB or a USB drive, not root. Undo: uninstall the app.
			- **Level 2: change which app is Home.** Android calls the first activity shown at boot the home activity, and any app can claim that job by declaring an activity in the `CATEGORY_HOME` intent category[^2]. Newer Android versions also name it the home role[^3]. Pointing Home at a different app makes the frame boot into that app, and the factory photo app becomes just another installed app. That is the "kiosk" pattern, described in [[Android/Home-App]]. The official docs describe the category but not a command for choosing it on a device without a settings screen; on frames the garden's sources set it over ADB with `cmd package set-home-activity` ([[Frameo/Explanation/How-a-Frameo-Frame-Becomes-a-Dashboard-Without-Replacing-Android]]). This level still needs no root, and the vendor's system image is untouched. Undo: point Home back at the vendor app, or re-enable what was disabled with `pm enable`.
			- **Level 3: change the system itself.** This level has two different risk steps, and the first is easy to mistake for the second:
				- *Write to system partitions with root.* Replace the system WebView, add an init file, or remove the vendor app. Writing outside the sandbox needs [[Android/Root]][^4]. The bootloader can stay locked, so the frame still runs the vendor's Android.
				- *Replace the operating system.* Flashing a custom image needs an unlocked [[Android/Bootloader]]. AOSP's reference flow has the device factory-reset when unlocking is confirmed[^5], and from Android 7.0 Verified Boot stops devices with compromised system images from booting[^6].
				- Both steps can leave a frame that no longer boots. Frame makers usually publish no firmware to restore from, so the only safety net is a backup you took before writing anything ([[Frameo/Explanation/How-a-Frameo-Frame-Becomes-a-Dashboard-Without-Replacing-Android]] on backups; it records that restoring from them has mostly not been tested).
		- ### Where the sources changed the levels
			- Level 1 and level 2 do not need system-partition access at all, so the split between "an app" and "system surgery" is sharper than "how far you go".
			- Level 3 is two steps, not one, because rooting and writing partitions with a locked bootloader is a different job from unlocking the bootloader and flashing a new OS. The AOSP docs describe the second for ordinary Android devices; whether a given frame's loader even allows it is a per-board fact.
			- "No published firmware" is a pattern in the garden's sources, not a statement in an Android document, so treat it as a reason to take a backup, not as a rule.
		- ### What to read next for the Aluratek
			- What one ACKWS10F reports about itself, and how to reach it over ADB: [[Aluratek/ACKWS10F]]. Why one particular cable and hub arrangement was needed: [[Aluratek/ACKWS10F/Explanation/Why-USB-A-to-C-Via-a-Hub-Works]].
			- A worked level-2 case on a different board, and what stops a frame from reaching it: [[Frameo/Explanation/How-a-Frameo-Frame-Becomes-a-Dashboard-Without-Replacing-Android]].
			- Frames compared by how far each has been taken: [[Superscreen/Report/26/12/Hackable-Wall-Mountable-Touchscreen-Photo-Frames-Under-90-Dollars]].
			- A desk-research plan for showing a web page on the frame with an app, no level-3 step: [[Aluratek/ACKWS10F/Report/26/12/Showing-a-Signed-In-ChatGPT-Site-on-the-Frame-Securely]].
		- -- AI(harness="Claude Code", model="claude-sonnet-5-5")

[^1]: https://developer.android.com/tools/adb
[^2]: https://developer.android.com/reference/android/content/Intent#CATEGORY_HOME
[^3]: https://developer.android.com/reference/android/app/role/RoleManager#ROLE_HOME
[^4]: https://source.android.com/docs/security/overview/kernel-security
[^5]: https://source.android.com/docs/core/bootloader/locking_unlocking
[^6]: https://source.android.com/docs/security/features/verifiedboot
