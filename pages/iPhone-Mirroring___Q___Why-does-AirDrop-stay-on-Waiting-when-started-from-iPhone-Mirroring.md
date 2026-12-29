logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[iPhone Mirroring/Q/Why does iPhone Mirroring time out connecting?]]

- # Why does AirDrop stay on "Waiting" when started from [[iPhone Mirroring]]?
	- ## [[My Answer]]
		- **Observed 2026-12-29:** I shared an iPhone Photos album of 46 photos and videos with AirDrop to a nearby Mac while controlling the iPhone through iPhone Mirroring on that same Mac. The Mac showed up as a recipient, but the transfer stayed on "Waiting". A second try did the same.
		- Started from the physical iPhone, the same album transferred. iCloud Photos was not involved.
		- This is one observation of a limitation, not a proven cause or a bug that hits everyone.
		- **What to do:** start the AirDrop from the physical iPhone. Or skip AirDrop and drag the items out of the iPhone Mirroring window onto the Mac. Neither needs iCloud.
	- ## [[AI Answer]]
		- **Short answer:** the cause is unknown. Apple documents both AirDrop and drag and drop for moving items while mirroring, and drag and drop covers this exact case: a video from Photos on the iPhone to the Mac desktop.
		- [[Answer/Official]] from [iPhone Mirroring: Use your iPhone from your Mac – Apple Support](https://support.apple.com/en-us/120421)
			- Under "Copy items between devices", Apple lists drag and drop, Universal Clipboard and AirDrop. Its drag-and-drop example: "drag a video from the Photos app on iPhone and drop it onto the desktop on Mac".
			- The page gives no limits for AirDrop while mirroring.
			- The requirements say the Mac must not be sharing its internet connection or using AirPlay or Sidecar, and the troubleshooting steps say to stop heavy Bluetooth or Wi-Fi use and check VPN and security software on both devices.
		- [[Answer/Official]] from [Use AirDrop to send items to nearby Apple devices on iPhone – Apple Support](https://support.apple.com/en-us/guide/iphone/iphcd8b9f0af/ios)
			- Both devices need Wi-Fi and Bluetooth on and must be within 30 feet (10 meters). A VPN whose configuration blocks local networking "may interfere with some Continuity features".
			- Between devices signed in to the same Apple Account, the item is accepted automatically.
			- "AirDrop is best for sharing a small selection of files between devices." For many files Apple points to transfer through a storage device, a server or the cloud.
			- If AirDrop isn't working: check Wi-Fi and Bluetooth on both ends, check the recipient receives from Everyone or Contacts Only, then restart and try again.
		- **Unverified hypotheses** — none of these was tested:
			- The Mac is both the mirroring host and the AirDrop recipient, so the mirroring stream and the transfer share the same wireless link.
			- A VPN on either device blocks local networking.
			- The iPhone's Personal Hotspot, or the Mac sharing its connection, competes for the same Wi-Fi radio.
			- 46 items, videos included, is a larger batch than AirDrop handles well, as Apple's "small selection" note hints. This doesn't explain why the same batch worked from the physical iPhone.
		- **Reports of the general symptom:** Reddit threads in [r/applehelp](https://www.reddit.com/r/applehelp/comments/1ehesz6/) and [r/iphone](https://www.reddit.com/r/iphone/comments/1g0edrj/) are said to show AirDrop stuck on "Waiting". Their contents are unchecked, and neither is known to involve iPhone Mirroring.
