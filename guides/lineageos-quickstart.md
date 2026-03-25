# LineageOS Quick Start

> Widest device support. Community-maintained Android.

**Official site:** https://lineageos.org  
**Device list:** https://wiki.lineageos.org/devices/

---

## What is LineageOS?
LineageOS is a free, open-source Android distribution based on AOSP. It supports hundreds of devices, receives regular security patches, and ships without Google apps by default.

---

## Install overview
1. Unlock bootloader (device-specific, see LineageOS wiki)
2. Flash LineageOS-compatible recovery (usually TWRP or LineageOS Recovery)
3. Sideload/flash LineageOS zip
4. Flash GApps package if needed (MindTheGApps, NikGapps, BiGGapps)
5. Reboot

---

## GApps choice
| Package | Size | Includes |
|---------|------|---------|
| **pico** | ~300MB | Play Store only |
| **nano** | ~400MB | + core Google apps |
| **micro** | ~500MB | + Gmail, Maps |
| **full** | ~1GB | Full Google suite |

**Download GApps:** https://mindthegapps.com or https://nikgapps.com

---

## LineageOS for microG
Variant that includes [microG](https://microg.org) — an open-source reimplementation of Google Play Services. Allows most Google-dependent apps to work without full Google Play Services.

**Site:** https://lineage.microg.org

---

## Tips
- Enable **Signature Spoofing** if you need microG or certain Xposed modules
- Use `adb sideload` for clean installs rather than internal storage
- Root with Magisk by patching the LineageOS `boot.img`

---

*See device-specific guides at [ROM Haven wiki](https://romhaven.wikioasis.org)*
