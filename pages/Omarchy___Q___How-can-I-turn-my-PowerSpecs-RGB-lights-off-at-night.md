logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[My/Dotfiles/Scheduled-Jobs]]

- # How can I turn my PowerSpec's RGB lights off at night? Can I control them with [[Omarchy]]?
	- ## [[AI Answer]]
		- **Short answer:** yes. [OpenRGB](https://openrgb.org) runs on Omarchy and supports both lighting controllers in the PowerSpec G439. One command turns every light off, and a systemd user timer can run it each night and turn the lights back on in the morning. Omarchy ships no lighting control and no hook that fires at a time of day, so the schedule has to come from a timer.
		- **What lights up, read on this machine on 2026-12-29**
			- The motherboard, an MSI PRO Z690-A WIFI DDR4, has an MSI Mystic Light controller on USB: `lsusb` shows `1462:7d25 Micro Star International MYSTIC LIGHT`. The board's addressable RGB headers run through it, so it drives the two Lian Li front fans, whose label reads `LED 5 V 0.432 A`, and most likely the CPU liquid cooler's pump and radiator fans.
			- The graphics card is an EVGA GeForce RTX 3070 Ti FTW3 Ultra: `lspci -nn` shows subsystem `3842:3797`. Its logo lights are on the card itself and are reached over the NVIDIA driver's I²C buses, not over USB.
			- The memory modules are Gold Key DDR4 with no known RGB, and `/dev/i2c-*` showed only the SPD chips (`ee1004`) for them.
			- OpenRGB isn't installed yet. `openrgb` is in Arch's `extra` repository at version 1.1.
		- **Does OpenRGB support them?**
			- The MSI board: yes. OpenRGB's MSI detector registers this exact controller, `REGISTER_HID_DETECTOR_PU("MSI Mystic Light MS_7D25", …, 0x1462, 0x7D25, …)`, in its tested list, in [MSIMotherboardControllerDetect.cpp](https://gitlab.com/CalcProgrammer1/OpenRGB/-/raw/master/Controllers/MSIMotherboardController/MSIMotherboardControllerDetect.cpp).
			- The EVGA card: yes. OpenRGB lists "EVGA GeForce RTX 3070 Ti FTW3 Ultra" with subsystem `0x3797` in [EVGAAmpereGPUControllerDetect.cpp](https://gitlab.com/CalcProgrammer1/OpenRGB/-/raw/master/Controllers/EVGAAmpereGPUController/EVGAAmpereGPUControllerDetect.cpp).
			- MSI's Mystic Light app and EVGA's Precision X1 run only on Windows, so OpenRGB is the Linux route for both.
		- **How to turn the lights off by hand**
			- 1. Install OpenRGB: `omarchy-pkg-add openrgb`, or `sudo pacman -S openrgb`. Both ask for your sudo password.
			- 2. Let your user reach the controllers. The USB controller needs a udev rule tagged `uaccess`; OpenRGB writes one with `openrgb --generate-udev-rules`, which you copy into `/etc/udev/rules.d/` with sudo, then reload udev. The graphics card's I²C buses belong to the `i2c` group (`/dev/i2c-0` is `root:i2c`, mode `660`), and your user is in `wheel` only, so add yourself with `sudo usermod -aG i2c $USER` and log in again.
			- 3. Check what OpenRGB finds: `openrgb --list-devices`. Each device lists its modes.
			- 4. Turn every light off: `openrgb --color 000000`. Leaving out `--device` applies the color to every device. `--mode off` works too on a device that lists a mode named Off.
			- 5. Turn them back on: save the look you want in the OpenRGB window as a profile, say `day`, then run `openrgb --profile day`.
		- **How Omarchy can do it on a schedule**
			- A systemd user timer is the Omarchy way to run something at a time of day; the dotfiles already run their scheduled jobs that way on Omarchy ([[My/Dotfiles/Scheduled-Jobs]]). Two timers would do it: one at, say, 23:00 that runs `openrgb --color 000000`, and one at 07:00 that runs `openrgb --profile day`. `Persistent=true` makes a time missed while the machine was asleep run at the wake.
			- Omarchy's hooks in `~/.config/omarchy/hooks/` fire on events such as `post-boot`, `theme-set` and `battery-low`, never on a clock, so they can't schedule this alone. A `post-boot.d` hook could still set the right state at each boot, since the lights come back on at power-up with the board's own setting.
			- Another choice ties the lights to the screen rather than the clock: Hyprland's idle daemon, `hypridle`, can run `openrgb --color 000000` in the listener that turns the display off and restore the profile in its `on-resume`.
			- If you never want the lights, turn them off once in the MSI firmware instead: the board's setup screen has an LED setting (MSI calls it EZ LED Control) that keeps the board's own lights and headers dark. That needs no software at all; which menu holds it on BIOS 1.M3 is still unchecked.
		- **For the dotfiles**
			- A nightly lights-off job would be a new entry in the dotfiles' scheduled-job declaration, which renders a systemd timer on Omarchy and a launchd agent on macOS from one place. Per [[My/AI/Rule/Build-Dotfiles-Behaviors-for-Every-Platform]], its spec has to say for each platform why it doesn't apply there: my Macs, WSL and a Codespace have no RGB controller for OpenRGB to drive. On Omarchy the job should check that OpenRGB finds a device, so it stays quiet on any Linux machine without lights. Filing that change is a follow-up to this question.
		- **Still to check on the machine**: that `openrgb --list-devices` shows both controllers once the udev rule and group are in place, and whether the liquid cooler's pump lights hang off the board's headers or a controller of their own.
