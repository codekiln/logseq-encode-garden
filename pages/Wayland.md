logseq-entity:: [[Logseq/Entity/Standard]]

- # [Wayland](https://wayland.freedesktop.org/)
	- The protocol a Linux desktop uses between apps and the program that draws the screen, the compositor. An app hands the compositor its window contents; the compositor arranges the windows, shows them, and passes keyboard and mouse input to the app in front.
	- It replaces the X Window System (X11), the older design in which a separate display server sat between apps and the window manager.
	- On [[Omarchy]] the compositor is [[Hyprland]], so tools that capture the screen or read keys there are Wayland tools: Omarchy's screenshot app `omasnap` asks the compositor for the pixels, and `wev` shows the key events the compositor sends.
	- Maintained by freedesktop.org.
