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
- **An x86_64 Umbrel** (Umbrel Home or a PC), until the image is also built for arm64 (Raspberry Pi 4/5). That
  happens on its own with the first Ashigaru release that ships a Linux aarch64 AppImage: the StartOS package then
  builds for both, and so does **Publish image**.

The desktop has its own login on top of Umbrel's: user `ashigaru`, and a password Umbrel generates and shows on
the app's page. It holds hot wallets, so lock them when you are done.

## Where the image comes from

`ghcr.io/linkinparkrulz/ashigaru-desktop` is the StartOS package's image, built from its release in
[Start9-Community/ashigaru-desktop-startos](https://github.com/Start9-Community/ashigaru-desktop-startos): the signed
Ashigaru Linux release, checked against its BIP47 release signature and checksums, inside a LinuxServer Selkies
desktop. `image/Dockerfile` adds what StartOS sets when it runs the container: the desktop's lock-down settings (no
terminal, no sudo, no app launcher) as defaults, and a refusal to start without `PASSWORD`.

## How a new version gets here

1. Ashigaru Desktop publishes a release. The upstream watch in
   [linkinparkrulz/ashigaru-desktop-startos](https://github.com/linkinparkrulz/ashigaru-desktop-startos) verifies it
   and opens an issue there with a link to the pull request into Start9-Community.
2. That pull request is merged. Start9-Community tags the release (`v<version>_<revision>`) and publishes it to the
   Start9 Community registry.
3. **Publish image** here (daily, or by hand from the Actions tab) builds that tag, checks that the desktop starts
   and asks for its login, pushes `ghcr.io/linkinparkrulz/ashigaru-desktop:<version>-<revision>`, and opens a pull
   request `image/<version>-<revision>` pinning it by digest in the Umbrel app and the Archipelago manifest
   (`.github/scripts/pin_image.py`).
4. Write `releaseNotes` in that pull request, test it on an Umbrel, and merge. Umbrels that added the store offer
   the update on their next store refresh.

Once, after the first push: make the `ashigaru-desktop` package public in its GitHub package settings, or Umbrel
cannot pull it. If **Publish image** says it may not open pull requests, allow GitHub Actions to create them
(Settings, Actions, General), or open the pull request from the link in the issue it opens instead.

The image is pinned by digest: a tag can be moved to another image, a digest cannot.

## Archipelago

`archipelago/` holds an [Archipelago](https://source.archipelago-foundation.org/lfg2025/archy) app manifest for the
same image. Archipelago has no community stores, so it is installed by copying the manifest to a node; see
`archipelago/README.md`.
