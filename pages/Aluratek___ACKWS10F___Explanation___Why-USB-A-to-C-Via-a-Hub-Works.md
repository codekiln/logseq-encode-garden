logseq-entity:: [[Logseq/Entity/Diataxis/Explanation]]
see-also:: [[Aluratek/ACKWS10F]], [[USB/Connector/Ref/USB-C]], [[USB/Connector/Ref/USB-A]], [[Android/ADB]]

- # Why does USB-A-to-C via a hub work when USB-C-to-C does not?
	- ## Observed on one ACKWS10F, [[2026-12-22 Tue]]
		- Direct USB-C-to-C cable: no USB enumeration on a Mac. ADB's device list was empty even though the photo frame was powered separately and displaying its Wi-Fi chooser.
		- With the same frame powered on, a USB-A-to-C data cable from the hub's USB-A socket to the frame's USB-C socket worked. The hub itself connected to the Mac over USB-C.
		- Diagram: `Mac USB-C ← hub USB-C plug | hub USB-A socket ← cable USB-A plug ─ cable USB-C plug → frame USB-C`. The frame's DC power adapter remains connected.
		- `ioreg -p IOUSB -w0` showed an Android device under the USB 2.1 hub; `adb devices -l` identified the exact model. This rules out the idea that ADB itself was necessarily disabled.
	- ## Leading explanation (inference, not yet verified on this board)
		- USB-C has configuration-channel pins (CC1 and CC2). A USB-C source uses a pull-up (Rp), and a sink presents pull-downs (Rd), allowing the source to detect a connection and determine cable orientation. A compliant source with a USB-C receptacle generally does not energize VBUS before attach detection; legacy USB-A hosts normally supply VBUS independently of a CC negotiation.
		- If the frame's USB-C port does not present the expected Rd termination, a direct C-to-C connection may never reach USB enumeration. Separate DC power can keep the display running without establishing that USB link. A legacy USB-A host through an A-to-C cable can supply VBUS and carry USB 2.0 data without requiring the frame to establish a C-to-C attach handshake with the Mac.
		- The cable and hub are not converting Android commands. They change the electrical attach path. Once attached, ordinary USB enumeration and ADB can work.
		- The [PF1007L Allwinner A33 guide](https://github.com/wesbos/photo-frame-dashboard/blob/main/docs/pf1007l-start-here.md) describes a similar USB-C termination hypothesis and recommends A-to-C. This is corroborating prior art, not a circuit measurement of this Aluratek board. A defective or charge-only C-to-C cable or different host-port behavior could also explain the observation; since both cable and topology changed, the experiment does not isolate the cause.
	- ## Primary sources
		- [USB Type-C cable and connector specification, rev. 2.0](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf#page=141), VBUS requirements and legacy connector exception; [configuration channel functional models](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf#page=154).
		- [Espressif USB Type-C hardware design guide](https://documentation.espressif.com/projects/esp-iot-solution/en/latest/usb/usb_overview/usb_typec_hardware_guide.html), CC/Rp/Rd and data roles.
	- -- AI(harness="ChatGPT dot", thread="Picframe Aluratek bring-up")
