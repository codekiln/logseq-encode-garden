logseq-entity:: [[Logseq/Entity/Diataxis/Reference]]
see-also:: [[Superscreen]], [[Person/Wes-Bos/GitHub/photo-frame-dashboard]], [[Android/ADB]], [[Aluratek/ACKWS10F/Report/26/12/Showing-a-Signed-In-ChatGPT-Site-on-the-Frame-Securely]]

- # Aluratek ACKWS10F (10.1-inch Wi-Fi photo frame)
	- 1280 × 800 IPS touchscreen, 32 GB internal storage, microSD, separate DC power supply, USB-A and USB-C ports. Best Buy SKU 6537437. Do not conflate it with AWS10F or AWFC10F.
	- ## Manuals
		- [Aluratek exact-model product page](https://aluratek.com/products/wifi-digital-photo-frame-with-touchscreen-ips-lcd-display-and-32gb-built-in-memory)
		- [English instruction manual, 2024](https://cdn.shopify.com/s/files/1/0721/5395/6674/files/WiFi_Frames_English_Manual_2024_All_SmartFrame_Without_Twitter_Facebook_a1464255-b491-456d-9b12-9767ceb1c1a5.pdf?v=1727368016). Pages 10–11 cover the 10.1-inch model: connector 8 is USB-C (B, computer transfer), 9 is USB-A, 10 is DC power, 11 is microSD.
		- [English quick-start guide, 2023](https://cdn.shopify.com/s/files/1/0721/5395/6674/files/WiFi_Frame_Quick_Start_Guide_2023-English.pdf?v=1727367269)
		- [[Anker/Adapter/USB-C Data Hub 4-in-1]] has the [A8309 hub user guide](https://salesforce-knowledge-download.s3.us-west-2.amazonaws.com/000028546/en_US/000028546.pdf). [[Syntech/Adapter/USB-C to 4-Port USB 3.0 Hub]] is another suitable USB-A hub for testing.
	- ## Independent compatibility report
		- [PR #348, exact model (open, December 2, 2026)](https://github.com/wesbos/photo-frame-dashboard/pull/348) and its [device report](https://github.com/wesbos/photo-frame-dashboard/pull/348/files) describe one unit tested from Windows 10. The author reports an Allwinner A33, Android 6.0.1/API 23, 1 GB RAM, WebView 44, and firmware `ACKWS10F_A33M_20260324-1856_V02`. The stock app is `com.idwell.cloudframe`, not Frameo.
		- USB ADB worked without key authentication in that unit. A custom Home kiosk was installed. That does not establish that every revision behaves the same way, that USB works on macOS, or that the unit is secure.
		- Stock Android 6.0.1 is below FrameOS's Android 7 requirement. A native APK built for API 23 or a minimal ES5-compatible WebView kiosk is a more plausible target. Verify actual firmware before making a design decision.
	- ## Bring-up: read-only first
		- Keep the frame off the network while evaluating its obsolete Android version and the reported unauthenticated debug service. No firmware flashing or root changes are needed to check USB connectivity.
		- Power the frame with its DC adapter. Connect a data-capable cable to the frame's USB-C transfer port, not its USB-A peripheral port. If a direct USB-C-to-USB-C cable yields no enumeration, try a USB-A-to-C data cable with the A end in a Mac-connected USB hub. This workaround was confirmed on one ACKWS10F (see observation log and [[Aluratek/ACKWS10F/Explanation/Why-USB-A-to-C-Via-a-Hub-Works]]). Related Allwinner device report: [PF1007L start here](https://github.com/wesbos/photo-frame-dashboard/blob/main/docs/pf1007l-start-here.md).
		- On macOS, `ioreg -p IOUSB -w0` shows the USB device tree. Install the official [Android SDK Platform-Tools](https://developer.android.com/tools/releases/platform-tools), then check `adb devices -l`. A blank ADB device list does not prove ADB is disabled if the USB connection itself never enumerates.
		- Once a device is listed, record its model, firmware, SDK, ABI, display and WebView version using read-only queries. Keep serial numbers, network identifiers, keys, private content and full dumps out of public notes.
		- ## Observation log
			- [[2026-12-22 Tue]]: one ACKWS10F powered on with its separate AC adapter and reached the Wi-Fi selection screen. Direct Mac USB-C to frame USB-A and direct USB-C to USB-C did not enumerate over USB in initial checks. No ADB device appeared after official Platform-Tools 37.0.3 was installed. No USB device was visible at that point.
			- Later the same evening, the frame was connected to a USB-A hub via an A-to-C data cable, with the hub attached to the Mac by USB-C. The Mac USB tree showed `Android` beneath the USB 2.1 hub; ADB reported one device with product `astar_ococci` and model `ACKWS10F`.
			- Read-only queries confirmed the same firmware as PR #348: `ACKWS10F_A33M_20260324-1856_V02`, Android 6.0.1/API 23, `armeabi-v7a`, 1280 × 800, `ro.adb.secure=0`, patch date 2016-07-05. No app installation or device configuration change was needed to obtain this information.
	- -- AI(harness="ChatGPT dot", thread="Picframe Aluratek bring-up")
