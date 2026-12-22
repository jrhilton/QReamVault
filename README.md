# QReamVault

**QReamVault** turns any digital file into printable sheets of QR codes—giving you a durable, offline, paper-based backup you can store in a binder, safe, or filing cabinet. When you need the file back, simply scan the sheets and let QReamVault reconstruct the original file with built-in SHA-256 integrity verification.

Designed for long-term cold storage and peace of mind in a world of digital uncertainty, QReamVault runs completely offline with zero cloud accounts, subscriptions, or tracking.

![Main menu](images/QReamVault.png)


## Features

* **Paper Backup for Any File:** Encode documents, keys, certificates, or any file format into organized, printable QR code sheets.
* **Built-In Integrity Verification:** Automatically verifies the restored file against its SHA-256 checksum during decoding so you know every byte is intact.
* **A4 & US Letter Support:** Choose between A4 or US Letter paper layouts to match your home or office printer.
* **Print Preview & Direct Printing:** Preview your generated QR sheets before sending them straight to your printer, or export them as PNG sheet images.
* **Optional GZip Compression:** Reduce the number of printed sheets by enabling GZip compression (automatically skipped if a file is already compressed).
* **Adjustable Chunk Size:** Fine-tune data density per QR code (100, 140, 180, or 220 bytes) to balance fewer pages against easier scanning.
* **100% Offline & Private:** Your files never leave your computer. Preferences are stored locally (`%LocalAppData%\QReamVault\settings.ini`), and no data is collected or transmitted.

## Storage Capacity & Page Estimates
QReamVault is best suited for smaller files, e.g., text files, zip files, password backups, etc.

> **Note:** Sizes below are based on the **compressed payload** (if GZip is enabled) plus the small binary header (~35 bytes + filename). Incompressible files like `.zip` or `.jpg` will match these numbers closely; plain text often shrinks significantly before being split into chunks.

| Chunk Size (bytes) | Storage / Page (bytes) | Storage / Page (KB) | 25 KB | 100 KB | 250 KB | 500 KB | 1 MB |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | 2,400 | 2.34 KB | 11 pages | 43 pages | 107 pages | 214 pages | 437 pages |
| 140 | 3,360 | 3.28 KB | 8 pages | 31 pages | 77 pages | 153 pages | 313 pages |
| 180 (default) | 4,320 | 4.22 KB | 6 pages | 24 pages | 60 pages | 119 pages | 243 pages |
| 220 | 5,280 | 5.16 KB | 5 pages | 20 pages | 49 pages | 97 pages | 199 pages |

The page count above can be halved by printing double-sided (duplex). 

If you have a high quality printer and scanner you can also try printing two pages per side (eg., 4 pages per double-sided sheet) but make sure to test-scan a restored copy before relying on it for long-term storage.

Although QR codes can technically hold more data the chunk size range supported by QReamVault was selected after extensive testing to ensure reliable recovery in real world situations.

## Examples
[Example 1 - test.txt](https://github.com/jrhilton/QReamVault/tree/main/examples/1)
* 555 KB file size ASCII text document
* 8.5 KB after GZip compression
* 48 QR codes across 2 pages
* 1 A4 sheet of paper using double-sided (duplex) printing

[Example 2 - Business expense budget.xlsx](https://github.com/jrhilton/QReamVault/tree/main/examples/2)
* 96 KB file size Excel .xlsx document
* 82 KB after GZip compression
* 456 QR codes across 19 pages
* 10 A4 sheets of paper using double-sided (duplex) printing

## Download & Installation

### Windows (Microsoft Store)

QReamVault is available on the Microsoft Store:

* **[Download QReamVault on the Microsoft Store](https://apps.microsoft.com/store/detail/9PCVC9CS1KHX?cid=DevShareMCLPCS)**

### GitHub Releases

* Standalone Windows release packages (`.exe` + bundled `.NET 8` runtime files) are published here on the **[GitHub Releases](https://github.com/jrhilton/QReamVault/releases)** page.

## Running on Linux (via Wine)

While QReamVault is built for Windows (.NET 8 Windows Forms), it works well on Linux using **Wine** with the standalone release folder (note: Wine cannot natively install Microsoft Store `.msix` packages).

* Encoding, decoding, settings, and GZip compression all work under Wine.
* Because Windows Forms' **Print Preview** dialog is a known weak spot in Wine, Linux users should **Encode to PNG** and preview/print the generated sheets using a native Linux image viewer.

For full step-by-step setup instructions, see **[Running QReamVault on Linux (Wine)](linux/running-qreamvault-on-linux-wine.md)**.

## Alternative Recovery Software (Cross-Platform)

If you ever need to recover files without QReamVault's Windows app or Wine, these reference decoders are included in the repository:

### Python 3
* A [Python 3](python3/README.md) decoder using OpenCV to read sheets locally.

### HTML / JavaScript
* A [HTML5 / JavaScript](html+javascript/README.md) decoder using `zxing-wasm` to read sheets in a browser (note: check its README for local hosting/offline notes if your browser restricts `file://` WASM loads).

## Privacy

QReamVault operates completely offline and does not collect, transmit, or share any personal data. [Privacy Policy](PRIVACY.md)

## License & Copyright

Copyright © 2026 James Hilton. All rights reserved. QReamVault is a trademark of James Hilton.
