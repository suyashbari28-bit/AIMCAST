# Aim Cast iPhone AirPlay integration — development branch

This branch starts the iPhone receiver integration without changing the existing Android ADB/scrcpy implementation.

## Current milestone

- Adds `iphone_receiver.py`, a small process adapter for a separately installed Windows iPhoneMirror receiver.
- Keeps iPhone receiver process management separate from Android scrcpy.
- Does not claim native AirPlay implementation, iPhone USB support, audio capture, or recording yet.
- Does not bundle third-party receiver binaries into Aim Cast.

## Testing prerequisite

For the first iPhone test, install a compatible Windows build of iPhoneMirror separately. In the planned Aim Cast UI, the user will be able to locate/select its `iPhoneMirror.exe`, launch the receiver, and stop it.

Project: https://github.com/RayrenSX/iPhoneMirror

The upstream project is GPL-3.0-only. Before redistributing its binaries or incorporating code, review its current license and comply with its source-distribution and notice requirements. This branch deliberately does not copy or bundle its binaries.

## First test checklist

1. Windows PC and iPhone are connected to the same non-guest Wi-Fi network.
2. Windows firewall allows the receiver on the private network.
3. Launch the receiver and confirm it is discoverable from iPhone Control Centre → Screen Mirroring.
4. Connect and verify picture stability, orientation, audio, and disconnect/reconnect.
5. Capture the receiver window in OBS using Window Capture.
6. Record measured results and test again after an iOS update.

USB support is out of scope for this first AirPlay milestone.
