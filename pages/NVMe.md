tags:: [[Diataxis/Explanation]]
alias:: [[Non-Volatile Memory Express]]
logseq-entity:: [[Logseq/Entity/Standard]], [[Logseq/Entity/Concept]], [[Logseq/Entity/Term/Acronym]]
see-also:: [[NVMe/M.2]]

- # Non-Volatile Memory Express (NVMe)
	- ## Overview
		- **NVMe** is the command protocol a computer uses to talk to flash storage over [[PCIe]]. It defines how the operating system queues reads and writes, how the drive reports completions, and how errors and power states work.
		- NVMe is a protocol, not a plug. The same NVMe drive can sit in an M.2 slot, a U.2 bay, a PCIe add-in card, or a USB enclosure; [[NVMe/M.2]] covers the most common of those form factors.
		- ![Samsung 980 PRO, a PCIe 4.0 NVMe drive on an M.2 2280 card](https://upload.wikimedia.org/wikipedia/commons/thumb/7/75/Samsung_980_PRO_PCIe_4.0_NVMe_SSD_1TB-top_PNr%C2%B00915.jpg/1280px-Samsung_980_PRO_PCIe_4.0_NVMe_SSD_1TB-top_PNr%C2%B00915.jpg)
			- A Samsung 980 PRO, a PCIe 4.0 NVMe drive on an M.2 2280 card. Image: D-Kuru, CC BY-SA 4.0, via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Samsung_980_PRO_PCIe_4.0_NVMe_SSD_1TB-top_PNr%C2%B00915.jpg)
	- ## Maintainer
		- NVM Express, Inc., an industry consortium, publishes the specification. Version 1.0 was published in 2011.
	- ## Normative links
		- The NVM Express specifications page lists the NVM Express Base Specification and the transport specifications, such as the one for PCIe. [^4]
	- ## Related standards
		- [[NVMe/M.2]] is the card and slot most NVMe drives use.
	- ## Context
		- Before NVMe, solid-state drives spoke AHCI over SATA, the same interface built for spinning hard disks. A hard disk has one read head moving across a platter, so AHCI offered one command queue holding 32 commands, and SATA III tops out at 6 Gb/s, about 550 MB/s of real throughput.
		- Flash has no moving parts and can serve many requests at once, so the old interface became the slowest part of the path. NVMe was designed from scratch for flash and attaches the drive directly to PCIe lanes, the same lanes a graphics card uses. An NVMe [[SSD]] is faster than a SATA SSD. [^1]
	- ## Key Principles
		- **Many queues instead of one**
			- NVMe allows up to 65,535 I/O queues, each holding up to 65,536 commands. In practice the driver creates one queue pair per CPU core, so cores submit work without waiting on each other or sharing a lock.
		- **Direct PCIe attachment**
			- The drive connects to PCIe lanes from the CPU or chipset with no SATA controller in between. Bandwidth follows the PCIe generation and lane count: a four-lane (x4) drive reaches about 3.5 GB/s on PCIe 3.0, about 7 GB/s on PCIe 4.0, and about 14 GB/s on PCIe 5.0. PCIe 4.0 runs at 16 GT/s, double the bandwidth of PCIe 3.0. [^2]
			- ![M.2 socket wired to the CPU for PCIe only](../assets/.remote/logseq-encode-garden/NVMe___Asset___Photo___CPU-Socket-Support-Table.jpg)
				- The M2_1 socket on an MSI PRO Z690-A WIFI DDR4, under its heatsink. The table printed beside it reads CPU, PCIE V, SATA X: its lanes come from the CPU, and it takes PCIe drives but not SATA ones.
		- **Shorter software path**
			- Submitting a command is a write to a queue in memory plus one register write, called a doorbell. Fewer steps per command means lower latency, which matters more than peak bandwidth for small random reads.
		- **Transport independence**
			- The command set is separate from the transport. NVMe over Fabrics (NVMe-oF) carries the same commands over Ethernet, Fibre Channel or InfiniBand, so a server can use a drive in another machine as if it were local.
	- ## Mechanism
		- The host keeps pairs of queues in system memory: a submission queue where it places commands and a completion queue where the drive posts results.
		- To issue a read, the driver writes a command into a submission queue and writes the new tail position to the drive's doorbell register.
		- The drive fetches the command, copies the data to or from host memory by direct memory access, writes a completion entry, and raises an interrupt.
		- The driver reads the completion entry and updates the completion queue's doorbell so the drive knows that slot is free again.
	- ## Examples
		- A laptop's internal SSD is almost always an NVMe drive on an M.2 2280 or 2230 card.
		- Server drives often use the U.2 or EDSFF form factors, which allow hot-swapping from the front of the chassis.
		- An external USB-C SSD is often an NVMe drive behind a bridge chip that translates USB storage commands to NVMe. The USB link, not the drive, sets the speed ceiling.
		- On Linux, NVMe drives show up as `/dev/nvme0n1`, where `nvme0` is the controller and `n1` is the first namespace on it.
	- ## Misconceptions
		- **"M.2 means NVMe."** M.2 is a card shape and connector. An M.2 slot can carry SATA, PCIe, or both, and a SATA M.2 drive looks nearly identical to an NVMe one. [^3]
		- **"An NVMe drive is fast in any slot."** A PCIe 4.0 drive in a PCIe 3.0 slot runs at PCIe 3.0 speed, and a slot wired with two lanes halves the bandwidth of a four-lane drive. A PCIe x4 drive can run at x2 when the slot supports it. [^3]
		- **"NVMe is a kind of SSD."** NVMe is the interface. The flash chips and the controller on the drive decide sustained write speed, endurance and behavior once the drive's cache fills.
	- ## Footnotes
		- [^1]: https://www.kingston.com/en/ssd/what-is-nvme-ssd-technology
		- [^2]: https://pcisig.com/faq?keys=3.0&page=1
		- [^3]: https://www.kingston.com/unitedkingdom/en/ssd/ssd-faq
		- [^4]: https://nvmexpress.org/specifications/
