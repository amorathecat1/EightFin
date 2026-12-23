# EightFin

Experimental ARMv7 Jellyfin client for iOS 8 and 9, derived from [LukeLeFox’s NineFin 0.8.0](https://github.com/LukeLeFox/NineFin/tree/b979e5e889cd0a653c595fcad6b2faa6af637668). Original code and resources credited to LukeLeFox under the [MIT license](LICENSE).

## Build status

[GitHub Actions](../../actions/workflows/build.yml) builds on pushes to main and supports manual runs. Download the **EightFin-armv7** artifact from a successful run and unzip it to get the IPA. It requires an installation method compatible with ad hoc signed legacy apps. No Apple distribution certificate is included.

The build checks both the bundle and executable for an iOS 8.0 minimum. EightFin 0.8.1 was tested by the project owner on an iPad 3 running iOS 8.4.1 (installation, server connection and video playback). The new 0.9.0 features still need device testing.

## Changes from NineFin

EightFin uses the iOS 12.4 SDK with an 8.0 deployment target, enables compiler checks for unguarded API use, and separates its bundle ID, Keychain, settings and background downloads from NineFin. Sign in again on first launch. Existing NineFin downloads stay with NineFin.

The original native HLS player, Jellyfin browsing, resume sync, subtitles and offline downloads are retained. Test sign-in, browsing, playback, seeking, resume after relaunch and an offline download on each OS before relying on the port.

## Playback quality (0.9.0)

Open the side menu to select Streaming quality, Resolution limit, or Playback stats. Changes apply to the next online playback.

- Fixed bitrate options: 0.8, 1, 1.5 (the existing default), 2, 2.5, 4, 6 and 8 Mbps. Fixed options retain HLS transcoding.
- Automatic: starts with a 4 Mbps Wi-Fi or 1.5 Mbps cellular/unknown-network cap. This is a connection-type heuristic, not continuous bandwidth measurement.
- Original if compatible: attempts direct play for a server-approved H.264/AAC MP4 with verified metadata, at most 8 Mbps, device-safe dimensions and frame rate, one video and one audio track, and subtitles off. Other files use HLS. A failed direct player retries using HLS.
- Resolution limit: automatic (device maximum), 480p, 720p or 1080p on supported models. The server can choose a lower output resolution. Legacy decoder limits remain in place.
- Playback stats: opt-in overlay showing the player presentation size, playback method, configured bitrate cap and indicated stream bitrate when AVPlayer reports it. It does not treat measured network throughput as video bitrate.

The bitrate settings are requested streaming limits, not guaranteed instantaneous bandwidth limits. Test compatible MP4 direct play, incompatible files, subtitles, resume, and all quality settings before relying on the release.

## Building

The workflow installs Theos and the cross-compiler on a GitHub-hosted Linux runner. With Theos and the 12.4 SDK already installed, run `make FINALPACKAGE=1 package` and `python3 ci/verify.py packages/*.ipa`.

Use HTTPS where supported. Legacy iOS may reject modern certificates. Plain HTTP exposes credentials and media traffic to network observers. Keep server details and logs containing tokens out of public issues.

This independent project is unaffiliated with Jellyfin.
