# Aim Cast v1.0.0 — Windows release source

This release is based on the latest supplied Aim Cast v0.15.1 Donate Edition source.
It includes the Donate button and embedded Google Pay QR code, existing app features,
and a Windows packaging workflow that bundles Android Platform Tools (ADB) and scrcpy.

## End-user experience
The intended deliverable is `AimCast_Setup_v1.0.0.exe`. Users install it and launch
Aim Cast from the Start Menu or optional desktop shortcut. Python, ADB, and scrcpy
are bundled; users do not install them separately.

The first USB connection still requires enabling USB debugging on the Android phone
and accepting its authorization prompt. Wi-Fi ADB may require the phone's TCP/IP or
Wireless Debugging setup depending on Android version and network configuration.

## Build through GitHub Actions
1. Create a GitHub repository and upload the contents of this folder.
2. Open the repository's **Actions** tab.
3. Run **Build Aim Cast Windows Installer** using **Run workflow** (or push tag `v1.0.0`).
4. When the workflow succeeds, open its run and download the
   `AimCast-Windows-Installer-v1.0.0` artifact.

This workflow runs on a Windows GitHub-hosted runner. It is not possible to produce
or verify the native Windows installer from this Linux workspace alone.

## Important release checks
- This package has not yet been built or tested on a clean Windows machine.
- The installer is currently unsigned; Windows may show an Unknown Publisher warning.
- Review and include applicable third-party license notices for Android Platform Tools,
  scrcpy, FFmpeg and other bundled components before public redistribution.
- Verify the official scrcpy release asset URL remains available when the workflow runs.
- Test USB, Wi-Fi, mirroring, audio forwarding, recording, reconnect, screenshots,
  donation QR visibility, and clean uninstall on Windows 10/11 x64 before public release.
