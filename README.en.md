# MatePad 11 DBY-W09 · Android 12L

[中文](README.md)

These are observations from eight port iterations on one tablet. Long-term stability was not tested. No flashable ROM is included.

| Area | Observed behavior |
|---|---|
| Boot and graphics | Booted with 120 Hz refresh and Adreno 650 acceleration |
| Connectivity and apps | Wi-Fi, ADB, Google Play sign-in and app installation, and YouTube playback worked |
| Audio | Internal speakers worked. Bluetooth connected but media was silent |
| Other issues | Camera unavailable. Some Settings pages crashed |
| Privileges | KernelPatch su returned UID 0 in the restricted SELinux shell domain. APatch Manager was installed but its service and resetprop were missing. Modules were unavailable |

## Bluetooth investigation

Media remained silent with these values present in iteration eight.

| Property | Value |
|---|---|
| persist.bluetooth.a2dp_offload.disabled | true |
| persist.vendor.btstack.enable.splita2dp | false |
| persist.vendor.qcom.bluetooth.enable.splita2dp | false |

The new persist.bluetooth.bluetooth_audio_hal.disabled property was absent on readback. Legacy A2DP drivers and configuration files were present. Which policy actually loaded remains unknown. Check runtime routing and policy selection before attributing the failure to HAL incompatibility.

## Offline checks

Use Python 3 with local inputs you are authorized to examine. Neither script connects to a device.

- python policy.py LIBRARY checks for defined dynamic ELF symbols containing loadConfigEv. Requires pyelftools. This combines two analysis drafts and omits fixed addresses and disassembly. Missing symbols are inconclusive.
- python layout.py SYSTEM_DIR checks three APK groups under an extracted system directory. This read-only rewrite of an image installation draft checks presence only. It cannot establish signatures, permissions, certification or sign-in.

Android 12L results do not establish GMS support on HarmonyOS 4.2.0.213. HarmonyOS restoration and GMS installation remain unverified here.

Independent research unaffiliated with Huawei or Google. Trademarks identify compatibility only. Keep firmware, apps, keys, device identifiers, raw logs and personal paths out of submissions.
