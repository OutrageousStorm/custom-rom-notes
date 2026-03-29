# TWRP Recovery Quick Reference

## Boot into TWRP

```bash
adb reboot recovery
# OR: fastboot boot twrp.img  (temp boot)
```

## Standard Wipe + Flash

```
Wipe → Advanced Wipe
  ✓ Dalvik/ART Cache
  ✓ Cache  
  ✓ System
  ✓ Data
  [Swipe to wipe]

Install → ROM.zip [Swipe]
Install → GApps.zip [Swipe] (optional)
Install → Magisk.zip [Swipe] (optional)

Reboot → System
```

## ADB Sideload (Recommended)

```
Advanced → ADB Sideload [Swipe to enable]

# On PC:
adb sideload rom.zip
adb sideload gapps.zip
```

## Backup Before Flashing

```
Backup → Select: Boot, System, Data
[Swipe to backup]

Saved to: /sdcard/TWRP/BACKUPS/
```

## Key Buttons

- Vol Up/Down = Navigate
- Power = Select
- Swipe Right = Confirm
- Swipe Left = Cancel

## If Stuck

```bash
adb shell reboot -f
```
