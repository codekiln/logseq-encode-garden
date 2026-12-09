logseq-entity:: [[Logseq/Entity/Question]]
see-also:: [[Omarchy/Install/Manual]]

- # How can I back up the BitLocker recovery key before installing Linux beside [[Windows]] 11?
	- ## [[AI Answer]]
		- **Short answer:** confirm from an admin shell whether BitLocker or device encryption is on. When it is off, there is no key to back up; block Windows from turning it on later. When it is on, save the recovery key in two places off the disk, check its ID, and suspend BitLocker before any firmware or boot-loader change.
		- ### Check the state from an admin shell
			- A non-admin shell can't read the encryption state, so open Terminal (Admin) with `Win+X`.
			- `manage-bde -status C:` shows Conversion Status, Percentage Encrypted, Protection Status and Key Protectors.
			- `(Get-BitLockerVolume C:).KeyProtector | Format-Table KeyProtectorType,KeyProtectorId` lists the protectors and their IDs without printing the recovery password.
			- `Get-Tpm` and `Confirm-SecureBootUEFI` show the TPM and Secure Boot state.
			- `msinfo32` shows a **Device Encryption Support** line.
		- ### When it is off
			- "Fully Decrypted", "Protection Off" and no key protectors mean there is nothing to back up.
			- Windows can still turn device encryption on by itself. Since 24H2 it no longer needs Modern Standby or HSTI. A change that makes the PC qualify, such as turning Secure Boot on, starts encryption, as does an administrator signing in with a Microsoft account or the setup screens after a clean install. [BitLocker overview · Microsoft](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/)
			- To stop that, set the `PreventDeviceEncryption` DWORD to `1` from the admin shell:
				- ~~~
				  New-ItemProperty HKLM:\SYSTEM\CurrentControlSet\Control\BitLocker -Name PreventDeviceEncryption -Value 1 -PropertyType DWord -Force
				  ~~~
			- Check the state again before any later firmware change.
		- ### When it is on
			- `manage-bde -protectors -get C: -Type RecoveryPassword` prints the 48-digit recovery password and its ID, the GUID in braces. Keep that output out of chats, tickets and logs.
			- If no Numerical Password protector exists, `manage-bde -protectors -add C: -RecoveryPassword` adds one. [manage-bde protectors · Microsoft](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/manage-bde-protectors)
			- Save at least two copies, kept off the Windows disk and off the disk Linux will go on. In Control Panel → BitLocker Drive Encryption → **Back up your recovery key**:
				- **Save to a file** on a USB drive.
				- **Print** it.
				- **Save to your Microsoft account**, offered only when Windows is signed in with one. The saved keys are listed at [aka.ms/myrecoverykey](https://aka.ms/myrecoverykey).
			- Check that the **Recovery key ID** on each copy matches the Numerical Password ID from `manage-bde`. The recovery screen shows the first 8 characters of the same ID.
		- ### Where Windows already saved a key
			- A PC signed in with a Microsoft account uploads the key to that account. A PC joined to Microsoft Entra or Active Directory saves it with the organization; `dsregcmd /status` shows the join state.
			- A PC signed in only with a local account uploads nothing. Device encryption there leaves the key unprotected even though the data is encrypted, until a recovery key is backed up. [BitLocker overview · Microsoft](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/)
		- ### Suspend BitLocker before firmware and boot-loader changes
			- Microsoft lists these as recovery triggers: turning off, disabling or clearing the TPM, including a CPU firmware TPM such as Intel PTT or AMD fTPM; firmware upgrades; boot manager changes; and changes to the TPM's PCR measurements. Turning Secure Boot on or off changes PCR7, and installing a Linux boot loader adds a boot entry. [BitLocker recovery overview · Microsoft](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview)
			- Suspending leaves the disk encrypted and lets Windows start without asking for the recovery key. A firmware visit and a Linux install take several reboots, so suspend until resumed instead of for one reboot:
				- ~~~
				  Suspend-BitLocker -MountPoint C: -RebootCount 0
				  ~~~
			- After Windows starts normally from the new boot menu, run `Resume-BitLocker C:`. [Suspend-BitLocker · Microsoft](https://learn.microsoft.com/en-us/powershell/module/bitlocker/suspend-bitlocker) · [BitLocker operations guide · Microsoft](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/operations-guide)
			- If the recovery screen appears anyway, the saved key unlocks the disk. [BitLocker recovery process · Microsoft](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-process)
		- ### Also before dual-booting
			- Turn off Windows Fast Startup. It leaves the Windows partition hibernated at shutdown, so Linux can only mount it read-only.
