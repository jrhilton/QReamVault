# QReamVault HTML/JavaScript Browser Recovery Tool

Recover files locally from printable QR backup sheets with no server upload and no app install—using either a single-file browser recovery tool (`Recovery.html`, powered by `zxing-wasm`, Web Crypto, and `DecompressionStream`).

## Features

- **Zero-install browser recovery (`Recovery.html`):** Loads sheet images locally, slices each page into a configurable grid, skips low-ink/empty cells on partial final sheets, decodes QR codes in WebAssembly (`zxing-wasm`), and triggers a direct download.
- **Paper presets & custom ratio cues:** Includes **A4** and **Letter** presets on a single desktop row (responsive on smaller screens), with a **Custom** mode that highlights the four ratio inputs (`topRatio`, `bottomRatio`, `leftRatio`, `rightRatio`) so manual overrides stand out.
- **Integrity & decompression:** Reassembles `Index/Total|Base64` chunks, parses the binary header (`[32B SHA-256][1B Flags][2B LE NameLen][UTF-8 Filename]`), decompresses GZip streams (`Flag = 1`) via `DecompressionStream("gzip")`, and verifies the payload SHA-256 via `crypto.subtle.digest`.
- **Per-sheet memory hygiene:** Processes sheets sequentially and releases intermediate bitmaps/canvases to reduce memory pressure on mobile browsers (such as iPhone Safari).
- **Live chunk status grid:** Renders `#NNN` status chips so you can spot missing chunks immediately and re-scan only the affected sheet.

## Running Locally

`crypto.subtle` and `DecompressionStream` require a **secure context** (`https://` or `http://localhost`). Opening `index.html` directly via `file://` is not recommended and may not work.

### Option 1: Python static server

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory .
```

Then open `http://localhost:8000` in your browser.

### Option 2: GitHub Pages

Host the repository on GitHub Pages so it is served over HTTPS. For production or offline-resilient releases, consider pinning or vendoring the `zxing-wasm` JS/WASM assets alongside `Recovery.html` rather than relying solely on third-party CDN imports.

## Usage

1. Select your QR sheet images in sheet order.
2. Choose **A4** or **Letter** (or adjust **Rows**, **Cols**, and the four ratio fields to switch to **Custom**).
3. Click **Decode & Recover**.
4. Check the `#NNN` chips and log output; once all chunks are present and SHA-256 matches, click the generated download link.

## Data Format

- **Chunk format:** `Index/Total|Base64`
- **Binary header:** `[32B SHA-256][1B Flag (0 = raw, 1 = GZip)][2B LE NameLen][UTF-8 Filename]`
- **Verification:** Full SHA-256 checksum comparison against the reassembled (and decompressed, if flagged) file bytes before enabling recovery download.

## Mobile & Browser Notes

- **iPhone Safari:** Process sheets in manageable batches if you hit memory limits on very high-resolution scans, and avoid plain non-`localhost` HTTP LAN URLs where `crypto.subtle` may be restricted.
- **Calibration:** If a Letter print or scan uses fixed physical margins or different cropping, tune the four ratios and update the preset values in `PAPER_PRESETS`.

## Licensing & Attribution

- QR decoding in `Recovery.html` uses `zxing-wasm` (MIT), backed by `zxing-cpp` / ZXing (Apache-2.0). It loads the required scripts from the internet at runtime.
