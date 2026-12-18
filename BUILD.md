# Building Lemur

Lemur ships as an Electron app that spawns a **frozen Python backend**
(PyInstaller), so end users need neither Python nor Node installed.

```
Electron (Lemur)  →  resources/lemur-server/lemur-server[.exe]  →  Flask  →  UI
```

Official installers for Windows, macOS (Apple Silicon and Intel) and Linux
(.deb and AppImage) are built by GitHub Actions — see [Releases](#releases). You only need a local build to test
packaging changes.

---

## Run from source (development)

```bash
pip install -r requirements.txt   # Python 3.12 recommended
npm install
npm start                         # Electron + `python app.py`
```

Or run just the backend and open it in a browser: `python app.py`, then visit
http://127.0.0.1:5000.

## Tests

```bash
npm test          # Node tests, then Python tests
```

Python tests use only the standard library (`unittest`) plus the app's own
dependencies. They redirect every per-user folder to a temporary directory, so
they never touch real Lemur data.

---

## Local installer build

1. **A clean Python environment** with only the backend's dependencies and
   PyInstaller, and with it activated so `pyinstaller` is on your PATH:
   ```bash
   python -m venv .venv-build
   # Windows: .venv-build\Scripts\activate    macOS/Linux: source .venv-build/bin/activate
   pip install -r requirements.txt pyinstaller
   ```
   The environment must NOT contain `anthropic`, `pytesseract` or `pillow` —
   their absence keeps the dropped AI/OCR features out of the bundle.

2. **Build:**
   ```bash
   npm run dist        # = npm run build:backend && npm run build:installer
   ```

| Step | Script | Output |
|------|--------|--------|
| Freeze backend | `build:backend` (PyInstaller via `build-backend.mjs`) | `<root>/dist/lemur-server/` |
| Package + installer | `build:installer` (electron-builder) | `<root>/installer/` |

`<root>` is `LEMUR_BUILD_ROOT` (default `C:/Lemur-build`). Heavy build I/O is
kept outside the source tree on purpose: PyInstaller writes thousands of temp
files, and a synced folder (OneDrive, iCloud, Dropbox) makes that slow and
prone to lock errors. Override it anywhere, e.g. `LEMUR_BUILD_ROOT=~/lemur-build`.

On Windows, adding the build root to Defender's exclusions speeds builds up
noticeably.

---

## Releases

`.github/workflows/build.yml` is run manually (Actions → **Build installers** →
Run workflow). Each platform (Windows, macOS arm64, macOS Intel, Linux) builds
on its own native runner, checks that the frozen backend starts and answers
(and, on Linux, that the packaged app starts), and keeps its installers as a
workflow artifact.

- **Publish unticked (the default): a dry run.** Nothing is released; download
  the installers from the run's **Artifacts** section to test them.
- **Publish ticked:** the run first creates a draft Release named after the
  version in `package.json`, and only once every platform has passed uploads
  all installers plus the auto-update metadata (`latest.yml`,
  `latest-mac.yml`, `latest-linux.yml`) and makes the Release live. The two
  Mac builds' `latest-mac.yml` files are merged into one so both kinds of Mac
  find their update.

Installed copies of Lemur check those releases and update themselves (Windows
and the Linux AppImage; macOS once builds are signed — see below).

To ship: bump `version` in `package.json`, push, run the workflow with
Publish ticked. If a platform fails, fix it and re-run the failed jobs; the
draft waits.

Runner deadlines to watch: Linux builds on `ubuntu-22.04` (oldest glibc, so the
widest compatibility), which GitHub retires on 17 April 2027; Intel Macs build
on `macos-15-intel`, GitHub's last Intel runner, due to go in 2027.

---

## How it's wired

- **`lemur-server.spec`** — PyInstaller one-folder build. Bundles `templates/`,
  `static/`, `locale/` and `package.json`; excludes the dropped AI/OCR deps.
- **`app.py`** — resolves `templates/`/`static/` via `sys._MEIPASS` when frozen,
  else the source folder.
- **`electron/main.js`** — spawns the frozen `lemur-server` when packaged, or
  `python app.py` in development; pins the user-data folder and passes it to the
  backend as `LEMUR_DATA_DIR`.
- **`electron-builder.config.js`** — minimal asar (Electron wrapper only); the
  frozen backend ships via `extraResources`.
- **`build/icon.ico`, `build/icon.png`** — app icons (generated from `static/logo.png`).

## Why the build config looks the way it does

- **`win.signAndEditExecutable: false`** — code signing and rcedit's
  icon/version editing both pull electron-builder's *legacy* `winCodeSign`
  archive, which contains macOS dylib **symlinks**. Extracting symlinks on
  Windows needs admin or Developer Mode, so on a normal account the build fails
  with *"Cannot create symbolic link: A required privilege is not held by the
  client."* Skipping both avoids the archive. Trade-off: `Lemur.exe` shows the
  default Electron icon in Explorer; the installer, shortcuts and the running
  window all use `build/icon.ico`.
- **macOS builds are ad-hoc signed** (`identity: '-'`) so Apple Silicon doesn't
  report the app as "damaged"; users still have to approve it once in System
  Settings → Privacy & Security.
- **Linux ships a .deb and an AppImage.** The .deb's post-install script adds
  the AppArmor profile Ubuntu 24.04+ needs for Electron's sandbox; the
  AppImage is the format electron-updater can update in place.

## Not yet done

- **Code signing.** Unsigned Windows installers trigger SmartScreen; unsigned
  macOS builds can't apply auto-updates and must be approved in Privacy &
  Security on first launch. Needs a Windows code-signing certificate and an Apple Developer
  Program membership (Developer ID + notarization).
