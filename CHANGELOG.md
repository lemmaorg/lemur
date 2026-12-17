# Changelog

All notable changes to Lemur. Versions follow the version in `package.json`;
installers are on the [Releases](../../releases) page.

## Unreleased

### Fixed
- **Page view jumped to the contents page.** In books with a linked table of
  contents, "go to the current page" (and anything else that looks up a page)
  could land on the contents page instead, because the contents links shared
  the page cards' `data-page` attribute.
- **Scrolling back in text view showed words in reverse order.** Earlier text
  loaded while scrolling up was inserted backwards.
- **Speed-reading display with the Arabic or Urdu interface.** Words in
  left-to-right scripts were drawn mirrored ("Alice" showed as "ice l A").

### Added
- `LEMUR_PROFILE_DIR` (running from source only): run against a separate,
  isolated profile that never copies in real user data. Handy for testing and
  screenshots.
- Screenshots and GIFs in the README; issue forms; Dependabot updates.

## 0.5.1 — 2026-12-17

### Security
- Restoring a `.lemurlib` backup could write files outside the data folder
  when given a crafted archive. Every entry is now checked first, and an
  unsafe archive is refused before anything is changed.
- The wallpaper upload now accepts only known image file types.
- Chromium's renderer sandbox is no longer switched off.
- Werkzeug pinned to 3.1.9; Discord RPC, electron-updater and
  electron-builder updated. Shipped JavaScript dependencies have no known
  vulnerabilities.

### Fixed
- Closing the app (when run from source) no longer leaves its Python backend
  running in the background, or tries to start a second one.
- The macOS installer builds on GitHub's current macOS runner.

## 0.5.0 — 2026-10-15

First public release.
