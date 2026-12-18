<p align="center">
  <img src="static/lemurtext.png" alt="Lemur" width="280">
</p>

<p align="center">
  A modular study platform for speed reading, annotation and knowledge mapping.<br>
  A desktop app for Windows, macOS and Linux. Free and open source. Made by <b>Lemma</b>.
</p>

<p align="center">
  <a href="../../releases/latest"><b>Download for Windows, macOS or Linux</b></a>
  &nbsp;·&nbsp; no account &nbsp;·&nbsp; no cloud &nbsp;·&nbsp; no telemetry
</p>

<p align="center">
  <img src="docs/images/speed-reading.gif" alt="Speed reading Alice's Adventures in Wonderland: the word display and the highlight on the page move together" width="860">
</p>

---

## See it in action

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="docs/images/library.png" alt="The Lemur library with four books">
      <p align="center"><b>Your library</b><br>PDFs and EPUBs with their covers, sorted into collections.</p>
    </td>
    <td width="50%" valign="top">
      <img src="docs/images/page-view.png" alt="Page view of an EPUB with the current word highlighted">
      <p align="center"><b>Read the real page</b><br>The highlight follows your place while the word display reads to you.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="docs/images/two-column.gif" alt="A two-column PDF: the reading highlight moves from the bottom of the first column to the top of the second">
      <p align="center"><b>Two-column papers, read in the right order</b><br>Column by column, not straight across.</p>
    </td>
    <td width="50%" valign="top">
      <img src="docs/images/lang-ar.png" alt="Lemur with its interface in Arabic, laid out right to left">
      <p align="center"><b>11 interface languages</b><br>Including right-to-left Arabic and Urdu.</p>
    </td>
  </tr>
</table>

<p align="center">
  <img src="docs/images/themes.png" alt="The reader in the Warm Sepia, Light and Nord themes">
  <br><em>Colour themes: Warm Sepia, Light and Nord (plus Dark, Dracula and your own).</em>
</p>

<sub>Screenshots use public-domain books from <a href="https://www.gutenberg.org">Project Gutenberg</a>.</sub>

## What it does

- **Speed reading** — RSVP word-by-word reading with adjustable speed, chunk
  size and optimal-recognition-point highlighting; shown in a focal strip, a
  floating bubble or a side panel, with focus, blur and blackout modes.
- **Page view** — read the real PDF/EPUB pages (scrolling or page-turn) while
  the reading position follows along, including correct column-by-column order
  on two-column papers.
- **Annotate** — notes, bookmarks, highlights and freehand drawing on pages,
  with multiple named annotation versions per book.
- **Study** — quizzes generated from the keywords you tag (fill-in, 4-choice,
  matching, and "click the region" questions on illustrations), plus a
  full-screen immersive quiz mode.
- **Map ideas** — a mind map per book, and a cross-book collage notebook you can
  clip text and figures into.
- **Make it yours** — colour themes, custom wallpapers, nine icon sets, and the
  interface in 11 languages (including right-to-left Arabic and Urdu).
- **Share and keep safe** — export a book with its annotations as a `.srbook`
  file, and back up or restore your whole library as a `.lemurlib` file.

Lemur has no account, no cloud and no telemetry — your books and notes never
leave your computer. Its only network traffic is checking this repository's
Releases for updates (plus Discord Rich Presence, off by default, which when
turned on shows the title and progress of the book you're reading in your
Discord status).

## Download

Get the latest installer from the [Releases](../../releases) page.

- **Windows:** run `Lemur-Setup-<version>.exe`. The build isn't code-signed yet,
  so if SmartScreen warns, choose **More info → Run anyway**.
- **macOS 13 or later:** open `Lemur-<version>-arm64.dmg` (Apple Silicon: M1
  and later) or `Lemur-<version>-x64.dmg` (Intel) and drag Lemur to
  Applications. The build isn't notarized yet, so macOS blocks it
  the first time you open it. To allow it:
  1. Open Lemur once and click **Done** on the warning.
  2. Go to **System Settings → Privacy & Security**, scroll down to the
     message about Lemur, and click **Open Anyway**.
  3. Open Lemur again and confirm with **Open Anyway** (you may be asked for
     your password).

  You only need to do this once. If macOS instead says the app "is damaged",
  run `xattr -dr com.apple.quarantine /Applications/Lemur.app` in Terminal and
  open it again.

- **Linux (x64):** on Debian or Ubuntu, install `Lemur-<version>-amd64.deb`
  (`sudo apt install ./Lemur-<version>-amd64.deb`). On other distributions,
  use `Lemur-<version>-x86_64.AppImage`: make it executable
  (`chmod +x Lemur-*.AppImage`) and run it. Some distributions need `libfuse2`
  for AppImages. Needs Ubuntu 22.04, Debian 12, Fedora 36 or newer.

Lemur checks for new versions and updates itself (Windows and the Linux
AppImage today; macOS once builds are signed).

## Your data

Your library, notes and settings live in a folder named **Lemur**:

| OS | Location |
|---|---|
| Windows | `%APPDATA%\Lemur` |
| macOS | `~/Library/Application Support/Lemur` |
| Linux | `~/.config/Lemur` |

Settings → Data & Backup can open this folder and make or restore backups.
Upgrading from a release that stored data in a `Lemma` folder copies it into
the new folder automatically and leaves the original untouched.

## Build from source

```bash
pip install -r requirements.txt   # Python 3.12 recommended
npm install
npm start
npm test                          # run the test suite
```

Packaging, releases and the reasoning behind the build setup are in
[BUILD.md](BUILD.md).

### Project layout

| Path | What it is |
|---|---|
| `app.py` | Flask backend: PDF/EPUB processing (PyMuPDF), reading order, the local API |
| `store.py` | Persistence: library, annotations, settings, backups, data-folder migration |
| `templates/index.html` | The whole frontend (UI, reader, quizzes, mind map, collage) |
| `electron/` | Desktop shell: window management, auto-update, storage migration |
| `locale/` | UI translations (one JSON file per language) |
| `tests/` | Automated tests (Python `unittest` and Node `node:test`) |

## Contributing

Bug reports and pull requests are welcome. Start with
[CONTRIBUTING.md](CONTRIBUTING.md); to report a security issue privately, see
[SECURITY.md](SECURITY.md).

## License

Lemur is free software, licensed under the
[GNU Affero General Public License v3.0 or later](LICENSE). You may use, study,
share and modify it; if you distribute a modified version, you must make its
source available under the same license.

Lemur builds on [PyMuPDF](https://github.com/pymupdf/PyMuPDF), Flask, Electron
and nine open-source icon sets — see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

© Lemma
