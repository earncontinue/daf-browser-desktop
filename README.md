# DAF Browser

**The official browser of hyperdaf.com**

DAF Browser is a fast, private, open-source web browser for Windows, built on
Chromium. It blocks ads and trackers by default, speaks your language with a
built-in Urdu keyboard, and keeps your data on your device.

- **Website:** https://hyperdaf.com
- **Source code:** https://github.com/earncontinue/daf-browser-desktop
- **Licence:** Mozilla Public License 2.0 (MPL-2.0)
- **Current version:** 0.1.0 (in development — first public release coming soon)

---

## Features

- **DAF Dashboard** — your homepage is a clean dashboard: search, live clock and
  weather, privacy stats, shortcuts, and your tools in one place.
- **DAF Guard** — native ad and tracker blocking. See how many trackers, ads and
  how much data and time you saved, right on your dashboard.
- **Full Chrome Web Store support** — install any Chrome extension (Manifest V3).
- **DAF Urdu** — write Urdu easily with a built-in phonetic keyboard
  (a=ا, b=ب, s=س, q=ق). Turn it on or off from Settings.
- **Speed Dial shortcuts** — your favourite sites in one click, up to 11 tiles.
- **Private Window** — browse without saving history on your device.
- **Tabs, bookmarks, history, downloads, passwords** — everything a modern
  browser needs, with a clean, fast interface.
- **Light mode by default** — with a dark mode choice in Settings.

## Privacy

DAF Browser is built to respect your privacy:

- No telemetry. DAF Browser does not send your browsing history or usage data
  to us.
- No account needed. You can use the browser without signing in.
- Trackers and ads are blocked by DAF Guard before they load.
- Your data stays on your device. See the full
  [Privacy Policy](PRIVACY-POLICY.md).

## Speed

DAF Browser is built slim and fast: fast startup, fast pages, low memory use.
We measure startup time, memory use, and benchmark scores on every release
and publish the results in the release notes.

## System requirements

- Windows 11 or Windows 10 (64-bit)
- 4 GB RAM minimum (8 GB recommended)
- About 500 MB free disk space
- Internet connection for setup and updates

## Download and install

1. Download the installer (`.exe`) from https://hyperdaf.com or from the
   Microsoft Store (`.msix`).
2. Run the installer and follow the steps.
3. DAF Browser opens with the DAF Dashboard as your homepage.

To update, DAF Browser checks for new releases and updates automatically.
You can also download the latest installer from the website at any time.

## Building from source

DAF Browser is open source. You can build it yourself:

1. Clone the repository (link added after the first public release).
2. Follow the staged GitHub Actions build (pinned `windows-2022` runner,
   slim release settings). A full clean build takes about 15–35 hours on
   free GitHub runners, split into stages of 6 hours or less.
3. The build produces `mini_installer.exe` and an `.msix` package.

Full build instructions live in `PROJECT-HANDOVER.md` in the same docs folder.

## Support

- Website: https://hyperdaf.com
- Found a problem? Open an issue on the GitHub repository.

## Licence

DAF Browser is released under the Mozilla Public License 2.0 (MPL-2.0).
Chromium is released under the BSD licence and other open-source licences.
See the `LICENSE` file in the repository for details.
