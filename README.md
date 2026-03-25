# 📱 Custom ROM Notes

Quick-reference guides and notes for Android custom ROM flashing.
Companion to [ROM Haven wiki](https://romhaven.wikioasis.org).

---

## Quick start
1. **Unlock bootloader** → see [Bootloader Unlock Guide](https://romhaven.wikioasis.org/wiki/Bootloader_Unlock_Guide)
2. **Flash custom recovery** (TWRP or OrangeFox)
3. **Flash ROM** → wipe data → install
4. **Flash GApps** (if needed)
5. **Root with Magisk** (optional)

---

## ROM choice guide

| Goal | ROM |
|------|-----|
| Maximum privacy | [GrapheneOS](https://grapheneos.org) (Pixel only) |
| Privacy + app compat | [CalyxOS](https://calyxos.org) (Pixel / some Fairphone) |
| Privacy on many devices | [DivestOS](https://divestos.org) (200+ devices) |
| Fully de-Googled | [/e/OS](https://e.foundation) (250+ devices) |
| Widest device support | [LineageOS](https://lineageos.org) |
| Pixel UI feel | [Pixel Experience](https://get.pixelexperience.org) / [PixelOS](https://pixelos.net) |
| Heavy customization | [crDroid](https://crdroid.net) / [Evolution X](https://evolution-x.org) |
| Android 15/16 features | [RisingOS](https://risingos.org) |
| Clean + stable | [Paranoid Android](https://paranoidandroid.co) |

---

## Flashing basics

```bash
# Unlock bootloader (after enabling OEM unlocking in dev options)
adb reboot bootloader
fastboot flashing unlock   # Pixel / most devices
fastboot oem unlock        # older devices

# Flash custom recovery
fastboot flash recovery twrp.img

# Boot into recovery
fastboot boot twrp.img     # temp boot (safer first time)

# Sideload ROM via ADB
adb sideload rom.zip
```

---

## Root with Magisk
1. Extract `boot.img` from the ROM zip
2. Patch it in the Magisk app → produces `magisk_patched.img`
3. `fastboot flash boot magisk_patched.img`
4. Reboot

---

## Must-have post-flash apps

| App | Why |
|-----|-----|
| [F-Droid](https://f-droid.org) | Open-source app store |
| [Aurora Store](https://auroraoss.com) | Play Store anonymously |
| [Magisk](https://github.com/topjohnwu/Magisk) | Root management |
| [LSPosed](https://github.com/LSPosed/LSPosed) | Xposed framework |
| [Shizuku](https://shizuku.rikka.app) | ADB-level access without root |
| [NetGuard](https://netguard.me) | No-root firewall |

---

## Device-specific guides → [ROM Haven wiki](https://romhaven.wikioasis.org)

*See also: [android-rom-guide](https://github.com/OutrageousStorm/android-rom-guide)*  
*Maintained by [OutrageousStorm](https://github.com/OutrageousStorm)*
