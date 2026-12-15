logseq-entity:: [[Logseq/Entity/Question]]

- # Is there a screenshot tool for [[Omarchy]]?
	- Asked [[2026-12-14 Mon]] in [[Omarchy/Log/26/12/14-Mon]]. Read from Omarchy's keybindings, menu and scripts on [[Omarchy/v/4/6/1]].
	- ## [[AI Answer]]
		- **Short answer:** yes, built in. Press [[Key/Print-Screen]]. Omarchy's screenshot tool is `omasnap` 1.27, its own screenshot and annotation app for [[Wayland]], from the `omarchy` [[pacman]] repository. Drag for a region, click a window, or click empty space for the whole monitor; the shot is saved, copied to the clipboard, and previewed for 7 seconds with an Edit button for annotating.
		- **Keys** (`default/hypr/bindings/utilities.lua`)
			- [[Key/Print-Screen]], or [[Key/Super]] + [[Key/Control]] + [[Key/Alt]] + [[Key/C]] — screenshot. The second works on keyboards without a Print Screen key.
			- [[Key/Super]] + [[Key/Control]] + [[Key/Print-Screen]] — extract text (OCR) from a region.
			- [[Key/Alt]] + [[Key/Print-Screen]] — start a screen recording, or stop the one running.
			- [[Key/Super]] + [[Key/Control]] + [[Key/C]] — the Capture menu.
		- **The Capture menu** — Omarchy menu → Trigger → Capture: Screenshot, Screenrecord (with no audio, desktop audio, microphone, or webcam), Text (OCR), QR Code, and Color (a color picker that copies the value).
		- **From a terminal** — `omarchy screenshot`, or `omarchy-capture-screenshot [smart|region|windows|fullscreen|scroll] [copy|save]`. Setting `OMARCHY_SCREENSHOT_DIR` changes where shots are saved.
