# QReamVault

**QReamVault** turns any digital file into printable sheets of QR codes—giving you a durable, offline, paper-based backup you can store in a binder, safe, or filing cabinet. When you need the file back, simply scan the sheets and let QReamVault reconstruct the original file with built-in SHA-256 integrity verification.

Designed for long-term cold storage and peace of mind in a world of digital uncertainty, QReamVault runs completely offline with zero cloud accounts, subscriptions, or tracking.

![Main menu](images/QReamVault.png)

---

## Features

* **Paper Backup for Any File:** Encode documents, keys, certificates, or any file format into organized, printable QR code sheets.
* **Built-In Integrity Verification:** Automatically verifies the restored file against its SHA-256 checksum during decoding so you know every byte is intact.
* **A4 & US Letter Support:** Choose between A4 or US Letter paper layouts to match your home or office printer.
* **Print Preview & Direct Printing:** Preview your generated QR sheets before sending them straight to your printer, or export them as PNG sheet images.
* **Optional GZip Compression:** Reduce the number of printed sheets by enabling GZip compression (automatically skipped if a file is already compressed).
* **Adjustable Chunk Size:** Fine-tune data density per QR code (100, 140, 180, or 220 bytes) to balance fewer pages against easier scanning.
* **100% Offline & Private:** Your files never leave your computer. Preferences are stored locally (`%LocalAppData%\QReamVault\settings.ini`), and no data is collected or transmitted.

---

## Storage Capacity & Page Estimates
QReamVault is best suited for smaller files, eg text files, zip files etc.

Assumes the default **6 × 4 grid (24 QR codes per page)**. Chunk size is measured in raw binary bytes stored per QR code (before Base64 encoding and `Index/Total|` headers).

> **Note:** Sizes below are based on the **compressed payload** (if GZip is enabled) plus the small binary header (~35 bytes + filename). Incompressible files like `.zip` or `.jpg` will match these numbers closely; plain text often shrinks significantly before being split into chunks.

| Chunk Size (bytes) | Storage / Page (bytes) | Storage / Page (KB) | 25 KB | 100 KB | 250 KB | 500 KB | 1 MB |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | 2,400 | 2.34 KB | 11 pages | 43 pages | 107 pages | 214 pages | 437 pages |
| 140 | 3,360 | 3.28 KB | 8 pages | 31 pages | 77 pages | 153 pages | 313 pages |
| 180 (default) | 4,320 | 4.22 KB | 6 pages | 24 pages | 60 pages | 119 pages | 243 pages |
| 220 | 5,280 | 5.16 KB | 5 pages | 20 pages | 49 pages | 97 pages | 199 pages |

The page count above can be halved by printed double sided. If you have a high quality printer and scanner you can try printing two pages side (eg 4 pages per doubled sided print).

## Download & Installation

### Windows (Microsoft Store)

QReamVault is available on the Microsoft Store:

* **[Download QReamVault on the Microsoft Store](https://apps.microsoft.com/store/detail/9PCVC9CS1KHX?cid=DevShareMCLPCS)**

### GitHub Releases

Standalone Windows release packages (`.exe` + bundled `.NET 8` runtime files) are a published here on the **[GitHub Releases](https://github.com/jrhilton/QReamVault/releases)** page.

---

## Running on Linux (via Wine)

While QReamVault is built for Windows (.NET 8 Windows Forms), it works well on Linux using **Wine** with the standalone release folder (note: Wine cannot natively install Microsoft Store `.msix` packages).

* Encoding, decoding, settings, and GZip compression all work under Wine.
* Because Windows Forms' **Print Preview** dialog is a known weak spot in Wine, Linux users should **Encode to PNG** and preview/print the generated sheets using a native Linux image viewer.

For full step-by-step setup instructions, see **[Running QReamVault on Linux (Wine)](/linux/running-qreamvault-on-linux-wine.md)**.

---

## Privacy

QReamVault operates completely offline and does not collect, transmit, or share any personal data.

---

## License & Copyright

Copyright © 2026 JamesHilton. All rights reserved. QReamVault is a trademark of JamesHilton.
