tags:: [[Diataxis/Explanation]]
logseq-entity:: [[Logseq/Entity/Concept]]

- # M.2
	- ## Overview
		- **M.2** is a specification for small internal expansion cards and the slot they plug into. It is the most common way an [[NVMe]] drive connects to a laptop or desktop motherboard.
		- M.2 describes the card's shape and the connector's pins. Which protocol runs over those pins, NVMe over PCIe or AHCI over SATA, depends on the card and on how the motherboard wired the slot.
		- PCI-SIG and SATA-IO introduced it in 2013 under the name Next Generation Form Factor (NGFF), as a replacement for mSATA and Mini PCIe cards.
	- ## Key Principles
		- **Size codes**
			- The four or five digits in a size code give width then length in millimeters. A 2280 card is 22 mm wide and 80 mm long.
			- Common sizes are 2230 (handhelds such as the Steam Deck, and many thin laptops), 2242, 2260, 2280 (most desktops and laptops) and 22110 (some servers and workstations).
			- A motherboard lists the lengths it accepts by where it places standoff screws.
		- **Keys**
			- A key is a notch in the card's edge connector that matches a ridge in the slot, so a card only fits a slot meant for it.
			- **M key** — up to four PCIe lanes, or SATA. NVMe SSDs use this key.
			- **B key** — up to two PCIe lanes, SATA or USB. Found on older SATA SSDs and cellular modems.
			- **B+M key** — notches for both, so the card fits either slot. Most SATA M.2 SSDs use this; it signals that the card does not use four PCIe lanes.
			- **A and E keys** — used for Wi-Fi and Bluetooth cards rather than storage.
		- **Slot wiring decides the protocol**
			- A slot can be wired for PCIe only, SATA only, or both. A SATA M.2 drive in a PCIe-only slot is not detected, even though it fits.
			- On many desktop boards, using a particular M.2 slot disables one or two SATA ports or splits PCIe lanes with another slot. The board manual lists these trade-offs.
		- **Thickness and sides**
			- Single-sided cards carry chips on one face only and fit thin laptops. Double-sided cards hold more flash but need clearance under the card.
	- ## Examples
		- A drive labeled "M.2 2280 PCIe 4.0 x4 NVMe" is 22 by 80 mm, has an M key, and uses four PCIe 4.0 lanes.
		- A drive labeled "M.2 2280 SATA" has the same shape but a B+M key, and is limited to SATA speed, about 550 MB/s.
	- ## Misconceptions
		- **"M.2 is a speed."** M.2 sets the shape. The protocol and the PCIe generation set the speed.
		- **"If it fits, it works."** Keys prevent some wrong pairings, but a B+M key SATA card fits an M-key slot that may have no SATA wiring.
