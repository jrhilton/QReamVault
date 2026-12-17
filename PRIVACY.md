# Privacy Policy for QReamVault

**Effective Date:** December 17, 2026\
**Developer:** James Hilton\
**Application:** QReamVault (Windows Desktop Utility)

---

## 1. Overview

QReamVault is a local, offline Windows desktop utility designed to encode files into printable QR code sheets and decode scanned QR sheets back into their original files with SHA-256 integrity verification.

Your privacy is important. **QReamVault does not collect, transmit, store, or share any personal data, usage telemetry, or file contents.**

---

## 2. Data Collection and Transmission

* **No Personal Data Collected:** QReamVault does not ask for, collect, or process your name, email address, location, device identifiers, or any other personally identifiable information.
* **No Internet Access or Cloud Uploads:** All encoding, optional GZip compression, printing, scanning/decoding, and SHA-256 verification occur 100% locally on your Windows device. Your files and QR code images are never uploaded to external servers or third parties.
* **No Analytics or Advertising:** QReamVault contains no analytics SDKs, crash reporting trackers, telemetry services, or advertising frameworks.

---

## 3. Local File Access and Storage

To perform its core functions, QReamVault interacts only with files and folders on your local computer:

* **User-Selected Files:** When you choose a file to encode, save generated QR sheet PNG images, select scanned images to decode, or save a restored file, QReamVault accesses only the specific files and directories you explicitly select through standard Windows file dialogs.
* **Application Settings:** Your local preferences (such as paper size, GZip compression option, and QR chunk size) are stored locally on your device in:

  ```text
  %LocalAppData%\QReamVault\settings.ini
  ```

  These settings remain strictly on your device and are never transmitted elsewhere. You can remove them at any time by deleting the file or uninstalling the application.

---

## 4. Third-Party Services and Libraries

QReamVault is built using .NET 8 and open-source libraries (such as ZXing) that run entirely offline within the application package. For full details on bundled open-source components, please refer to the `THIRD-PARTY-NOTICES.txt` file included with the application.

---

## 5. Children's Privacy

Because QReamVault does not collect any personal information from any user, it does not knowingly collect personal information from children under the age of 13 (or the applicable age of digital consent in your jurisdiction).

---

## 6. Changes to This Privacy Policy

If future updates to QReamVault introduce features that change how data is handled, this Privacy Policy will be updated on this page with a revised effective date.

---

## 7. Contact

If you have any questions about this Privacy Policy or QReamVault, please contact the developer via the GitHub repository issues page or the support contact listed on the **Microsoft Store** listing for QReamVault.