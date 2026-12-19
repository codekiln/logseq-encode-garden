logseq-entity:: [[Logseq/Entity/Term]], [[Logseq/Entity/Term/Acronym]]
alias:: [[Application Binary Interface]]

- # Application Binary Interface (ABI)
	- The CPU instruction set and calling conventions a native [[Android]] binary is built for. Android's ABIs are `arm64-v8a` (64-bit ARM), `armeabi-v7a` (32-bit ARM), `x86` and `x86_64` ([official docs](https://developer.android.com/ndk/guides/abis)).
	- A device lists the ABIs it runs in `ro.product.cpu.abilist`. A 64-bit chip can run a 32-bit-only Android userspace, as many photo frames do, and then only `armeabi-v7a` builds install.
	- [[FrameOS]] ships an APK for each of `arm64-v8a` and `armeabi-v7a`.
