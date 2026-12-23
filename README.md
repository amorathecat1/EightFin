# EightFin

Experimental ARMv7 Jellyfin client for iOS 8 and 9, derived from [LukeLeFox’s NineFin 0.8.0](https://github.com/LukeLeFox/NineFin/tree/b979e5e889cd0a653c595fcad6b2faa6af637668). Original code and resources credited to LukeLeFox under the [MIT license](LICENSE).

## Build status

[GitHub Actions](../../actions/workflows/build.yml) builds on pushes to main and supports manual runs. Download the **EightFin-armv7** artifact from a successful run and unzip it to get the IPA. It requires an installation method compatible with ad hoc signed legacy apps. No Apple distribution certificate is included.

The build checks both the bundle and executable for an iOS 8.0 minimum. Device compatibility is unverified. The first test targets are iOS 8.4.1 and 9.3.5.

## Changes from NineFin

EightFin uses the iOS 12.4 SDK with an 8.0 deployment target, enables compiler checks for unguarded API use, and separates its bundle ID, Keychain, settings and background downloads from NineFin. Sign in again on first launch. Existing NineFin downloads stay with NineFin.

The original native HLS player, Jellyfin browsing, resume sync, subtitles and offline downloads are retained. Test sign-in, browsing, playback, seeking, resume after relaunch and an offline download on each OS before relying on the port.

## Building

The workflow installs Theos and the cross-compiler on a GitHub-hosted Linux runner. With Theos and the 12.4 SDK already installed, run `make FINALPACKAGE=1 package` and `python3 ci/verify.py packages/*.ipa`.

Use HTTPS where supported. Legacy iOS may reject modern certificates. Plain HTTP exposes credentials and media traffic to network observers. Keep server details and logs containing tokens out of public issues.

This independent project is unaffiliated with Jellyfin.
