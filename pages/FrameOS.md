logseq-entity:: [[Logseq/Entity/Software/Project]]
date-created:: [[2023-07-21 Fri]]

- # [FrameOS](https://frameos.net/)
	- Source repository: [FrameOS/frameos](https://github.com/FrameOS/frameos). [[GitHub/Star]]: 535 (checked 2026-12-19).
	- Operating system for single-function smart frames, such as a kitchen calendar, a photo frame, a meeting room display or a dashboard. Scenes are built in a browser editor or installed from a scene store, then render on the device itself.
	- Licensed AGPL-3.0.
	- Frame runtime written in Nim; backend in [[Python]]; editor and admin front end in [[TypeScript]].
	- Latest release [v2026.12.6](https://github.com/FrameOS/frameos/releases/tag/v2026.12.6), published 2026-12-18.
	- ## Where it runs
		- Raspberry Pi with an e-ink, LCD or HDMI display: flash the generic SD image, join the `FrameOS-XXXX` hotspot, and manage the frame from the admin page it serves.
		- ESP32-S3 boards and ready-made e-paper frames, such as the Seeed reTerminal line and the Waveshare ESP32-S3 PhotoPainter, flashed from Chrome or Edge at [flash.frameos.net](https://flash.frameos.net/). The [device database](https://frameos.net/devices/) lists supported panels.
		- Boards too small to render, the ESP32-C3 in a TRMNL and the Pico W in a Pimoroni Inky Frame, run as thin clients that show pictures drawn by the backend.
		- A virtual frame shows scenes in any browser or tablet, and [playground.frameos.net](https://playground.frameos.net) runs the runtime in a browser.
		- Frames are managed standalone, from a self-hosted backend (a Docker container or a Home Assistant add-on), or from FrameOS Cloud.
	- ## On [[Android]]
		- The [Android frame guide](https://frameos.net/guide/android/) covers the FrameOS Frame app, which makes an Android device a frame rather than a remote control.
		- Each release ships two APKs, `arm64-v8a` for 64-bit ARM and `armeabi-v7a` for 32-bit ARM. It needs Android 7.0 or newer and no [[Android/Root]]; there is no x86 build.
		- Scenes render on the device, and every finger on a touchscreen is its own pointer.
		- Chosen as the [[Android/Home-App]], it starts by itself when the device boots.
		- On a photo frame it replaces the vendor app without replacing Android: [[Frameo/Explanation/How-a-Frameo-Frame-Becomes-a-Dashboard-Without-Replacing-Android]].
		- A browser on the same network reaches its admin panel at `http://<address>:8787/admin`, signed in as `admin` with a password the frame generates on first start.
		- Tested on a DPF103 digital photo frame (1280×800, Android 7.1, 32-bit) and a Motorola Razr+ 2025 (Android 16, 64-bit). Android 16 tablets are listed as not yet tried.
		- Updates install by hand over the old APK; the backend and the cloud cannot update an Android frame. On the DPF103, touch stops answering after a touch with more than one finger until the frame restarts.
		- [[Frameo]] frames under $90 that meet its requirements on paper: [[Superscreen/Q/Which-wall-mountable-color-touchscreen-Frameo-frames-under-90-dollars-can-run-Superscreen-or-FrameOS]].
