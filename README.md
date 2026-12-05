# Ashigaru Desktop store

An [Umbrel](https://umbrel.com) community app store with one app, **Ashigaru Desktop**: the Ashigaru Bitcoin
wallet running on your Umbrel and streamed to your browser, so it keeps mixing while your computer is off.

## Add the store

In umbrelOS, open the App Store, then the menu (⋯) → **Community App Stores**, and paste:

```
https://github.com/linkinparkrulz/ashigaru-desktop-store
```

Requirements:

- **umbrelOS 2.0 or later.** The app opens over HTTPS (the desktop's video stream needs a secure context in the
  browser), which older umbrelOS cannot do.
- **An x86_64 Umbrel** (Umbrel Home or a PC). Ashigaru publishes no Linux build for ARM, so a Raspberry Pi will
  not run it.

The desktop has its own login on top of Umbrel's: user `ashigaru`, and a password Umbrel generates and shows on
the app's page. It holds hot wallets, so lock them when you are done.

## Where the image comes from

`ghcr.io/linkinparkrulz/ashigaru-desktop` is built by
[ashigaru-desktop-startos](https://github.com/linkinparkrulz/ashigaru-desktop-startos) (`publish-image.yml`) from
the same Dockerfile as the StartOS package: the signed Ashigaru Linux release, checked against its BIP47-signed
checksums, inside a LinuxServer Selkies desktop.

## Releasing a new version

1. Tag the release in ashigaru-desktop-startos (`v<version>_<rev>`). Its **Publish image** run prints the image
   reference, `ghcr.io/linkinparkrulz/ashigaru-desktop:<version>-<rev>@sha256:<digest>`.
2. Here, put that reference in `ashigaru-desktop/docker-compose.yml`, set `version` in
   `ashigaru-desktop/umbrel-app.yml` to the Ashigaru version, and write `releaseNotes`.
3. Push to `main`. Umbrels that added the store offer the update on their next store refresh.

Always pin the digest: a tag can be moved to another image, a digest cannot.
