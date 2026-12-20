# Changelog

All notable changes to Lemur. Versions follow the version in `package.json`;
installers are on the [Releases](../../releases) page.

## 0.5.3 — 2026-12-19

### Added
- **Linux installers:** a `.deb` for Debian and Ubuntu, and an AppImage for
  other distributions (x64; Ubuntu 22.04, Debian 12, Fedora 36 or newer).
- **Intel Mac installers** alongside the Apple Silicon ones.

### Changed
- The release workflow tests every platform's build before keeping it, can do
  a dry run that builds without releasing, and publishes all platforms
  together.
- macOS builds no longer make a block map for the `.dmg` (updates use the
  zip), which fixes the Apple Silicon build freezing in CI. Packaging also
  stops after 15 minutes, so any other freeze fails quickly.

### Security
- Updated `semver` inside the auto-updater to 7.8.6 (fixes a moderate
  denial-of-service bug in version parsing, GHSA-rfgr-cjwv-66j6).

## 0.5.2 — 2026-12-17

### Security
- **Electron 31 → 45** (Chromium 126 → 156), bringing over a year of browser
  security fixes. macOS builds now need macOS 13 or newer.
- The app page now has a Content-Security-Policy: it can only load from and
  connect to Lemur's own local server.

### Fixed
- The pop-out player opens as its compact strip again (newer Electron
  enforced the panels' 300 px minimum height).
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
