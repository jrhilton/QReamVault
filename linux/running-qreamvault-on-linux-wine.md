# Running QReamVault on Linux (via Wine)

QReamVault is a .NET 8 Windows Forms desktop utility built for Windows. While it is officially distributed for Windows (including via the Microsoft Store), you can run the standalone `.exe` release folder on Linux using **Wine**.

---

## Prerequisites

* **Linux** with **Wine** installed (64-bit)
* The **QReamVault** Windows application folder containing `QReamVault.exe` and its bundled `.NET 8` runtime files (self-contained release folder—do **not** use the Microsoft Store `.msixupload` package, as Wine cannot natively install MSIX packages)

---

## 1. Create a Dedicated 64-Bit Wine Prefix

Using an isolated Wine prefix keeps QReamVault separate from your default `~/.wine` environment:

```bash
export WINEPREFIX="$HOME/.wine-qreamvault"
export WINEARCH=win64
wineboot -u
```

---

## 2. Launch QReamVault

Change into the folder containing `QReamVault.exe` (keeping the working directory inside that folder so relative DLLs and assemblies resolve correctly), then launch it with Wine:

```bash
cd /path/to/your/qreamvault/folder
WINEPREFIX="$HOME/.wine-qreamvault" wine ./QReamVault.exe
```

### Where Settings Are Stored

QReamVault writes your preferences (`PaperSize`, `UseGZip`, `ChunkSize`) locally inside the Wine prefix at:

```text
~/.wine-qreamvault/drive_c/users/<your-username>/AppData/Local/QReamVault/settings.ini
```

---

## 3. What Works & Known Limitations

* **Working:**
  * Settings (`settings.ini` reading and saving)
  * Encoding files to printable QR sheet `.png` images
  * Decoding scanned QR sheet images back to the original file with SHA-256 verification
  * Optional GZip compression
* **Known Limitation — Print Preview:**
  * Windows Forms' `PrintPreviewDialog` is a known weak spot in Wine and may hang, fail to render, or crash when opened.

### Recommended Printing Workaround on Linux

Instead of using the built-in **Print Preview / Print** button under Wine:

1. Click **Encode** to save your QR backup sheets as `.png` images (`_QR_Sheets_A4` or `_QR_Sheets_Letter` folder).
2. Open and preview the generated `.png` sheets with your native Linux image viewer.
3. Print directly from Linux via CUPS at full sharpness (avoiding Wine DPI/scaling quirks on QR modules).

---

## 4. Troubleshooting

If QReamVault fails to launch or exits unexpectedly, capture Wine's debug log to see which DLL or module failed:

```bash
WINEPREFIX="$HOME/.wine-qreamvault" WINEDEBUG=+loaddll wine ./QReamVault.exe > /tmp/wine-qrv.log 2>&1
```

To check whether Wine sees your Linux/CUPS printers:

```bash
WINEPREFIX="$HOME/.wine-qreamvault" wine control printers
```
