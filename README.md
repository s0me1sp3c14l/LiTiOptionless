![LiTiOptionless Social Preview](social-preview.png)

# LiTiOptionless

[![Release](https://img.shields.io/badge/release-v1.0.0-8B5CF6)](https://github.coms0me1sp3c14l/LiTiOptionless/releases/tag/v1.0.0)
[![License: MIT](https://img.shields.io/badge/license-MIT-22C55E)](LICENSE)
[![Platform: Linux](https://img.shields.io/badge/platform-Linux-38BDF8)](#quick-install-debian--ubuntu--linux-mint)

Modern PyQt6 desktop configurator and low-latency background daemon for multi-button wireless mice on Linux (built on top of `logiops` / `logid`, HID++ 2.0, `evdev`, AT-SPI2, and `pynput`).

## Features
- **Interactive Vector Device View & Pairing:** Clickable button callouts with automatic device detection, live battery/connection status, and built-in Bolt USB & Bluetooth pairing.
- **Per-App Radial Orbit Rings & Center Hold Modifier:** 8-bubble radial menu with automatic `WM_CLASS` profile switching, built-in templates (e.g., Inkscape tools), and a scroll-through center hold modifier (such as holding `Ctrl` to zoom while keeping the ring open).
- **Dedicated Haptics Engine (HID++ `0x19B0` & `0x19C0`):**
  - Configurable haptic strength, waveform patterns (`0–14`), and thumb haptic panel pressure threshold.
  - **UI Hover Micro-Ticks (AT-SPI2):** Subtle per-profile tactile feedback when hovering over buttons, browser tabs, menus, or web links with dedicated hover intensity.
  - **Mail & Messenger Vibration Alerts:** Custom per-app haptic waveforms (Thunderbird, Telegram, Signal, Discord, Slack, and general notifications) with dedicated alert intensity and priority lock so active alerts are never interrupted by hover ticks.
- **Smooth Proportional 4-Way Gestures:** Hold the thumb gesture button and move the mouse to smoothly adjust display brightness, fine volume (with native desktop OSD), or custom shortcuts.
- **Application-Specific Profiles:** Automatic `WM_CLASS` window detection, one-click window class picker, profile duplication, and `.json` import/export (`YYYYMMDD_litio_<profile>.json`).
- **Pointer & Scroll Tuning:** Live DPI slider (`400`–`4000 DPI`), SmartShift free-spin threshold and ratchet torque control, natural scroll inversion, and native horizontal thumbwheel pass-through (`divert: false`).
- **Multilingual Interface (5 Languages):** Full UI and Orbit Ring support in **Deutsch (`de`)**, **English (`en`)**, **Español (`es`)**, **Français (`fr`)**, and **Esperanto (`eo`)** with automatic system locale detection.

## Quick Install (Debian / Ubuntu / Linux Mint)
```bash
git clone https://github.com/s0me1sp3c14l/LiTiOptionless.git
cd LiTiOptionless
./install.sh
```

## Disclaimer
LiTiOptionless is an independent open-source project for Linux and is not affiliated with, endorsed by, or sponsored by any hardware manufacturer.

## Developing Custom Special Bubbles
A template and architectural overview for creating custom special bubbles (click + scroll wheel + thumbwheel + gauge) can be found in [SPEZIAL_BUBBLES_GUIDE.md](SPEZIAL_BUBBLES_GUIDE.md).
