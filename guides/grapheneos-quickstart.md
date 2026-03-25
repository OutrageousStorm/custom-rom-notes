# GrapheneOS Quick Start

> Maximum privacy. Pixel devices only.

**Official site:** https://grapheneos.org  
**Install tool:** https://grapheneos.org/install/web (browser-based, easiest)

---

## Compatible devices (as of 2026)
- Pixel 6, 6a, 6 Pro
- Pixel 7, 7a, 7 Pro
- Pixel 8, 8a, 8 Pro
- Pixel 9, 9 Pro, 9 Pro XL, 9 Pro Fold
- Pixel Fold
- Pixel Tablet

---

## Install steps (web installer — recommended)
1. Enable **OEM unlocking** in Developer Options
2. Go to https://grapheneos.org/install/web in Chrome/Chromium
3. Connect device via USB
4. Follow on-screen prompts — the installer handles everything
5. Lock bootloader again after install (GrapheneOS works with locked bootloader)

---

## Key features
- **Hardened memory allocator** (hardened_malloc)
- **Network permission toggle** per app
- **Sensors permission toggle** per app
- **Sandboxed Google Play** — runs Play Store in an isolated sandbox
- **Auto-reboot** — configurable lock timeout
- **Exploit mitigations** beyond AOSP

---

## Post-install setup
- Install Sandboxed Google Play if you need Play apps: Settings → Apps → Install Google Play
- Use [Vanadium](https://github.com/GrapheneOS/Vanadium) (hardened Chromium, built-in)
- Enable **Storage Scopes** for granular file access control
- Set up **Auditor** app for hardware attestation

---

*Source: [GrapheneOS official docs](https://grapheneos.org/usage)*
