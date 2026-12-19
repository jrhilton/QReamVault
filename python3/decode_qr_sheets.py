#!/usr/bin/env python3
"""Decode QReamVault QR code sheets (including partial final sheets) with OpenCV.

How it works at a high level:
1. Splits each sheet image into a configurable grid (default 6x4) and skips empty cells.
2. Uses OpenCV's QRCodeDetector with a fast pass first, then scaling/threshold fallbacks.
3. Parses each QR payload ("Index/Total|Base64"), sorts chunks 1..N, and Base64-decodes them.
4. Strips the QReamVault binary header, optionally GZip-decompresses, and verifies SHA-256.
5. Writes the recovered file under the original filename (sanitized with os.path.basename).
"""

import argparse
import base64
import gzip
import hashlib
import os
import struct
import sys
from pathlib import Path

import cv2
import numpy as np


def silence_opencv_logs() -> None:
    """Reduce noisy OpenCV C++ decoder warnings (for example, ECI notices) on stderr."""
    try:
        cv2.utils.logging.setLogLevel(cv2.utils.logging.LOG_LEVEL_ERROR)
    except AttributeError:
        # Older OpenCV builds may not expose cv2.utils.logging in Python.
        pass


def decode_qr_crop(detector: cv2.QRCodeDetector, crop: np.ndarray) -> str | None:
    """Attempt to decode a single QR crop using a fast path before heavier fallbacks.

    Adding white padding restores the quiet zone QR decoders expect, and upscaling
    helps OpenCV resolve dense modules on scanned sheets.
    """
    gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY) if crop.ndim == 3 else crop
    padded = cv2.copyMakeBorder(gray, 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=255)

    # Fast path: try common cubic upscales and Otsu binarization first.
    for scale in (3, 4):
        resized = cv2.resize(padded, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
        val, _, _ = detector.detectAndDecode(resized)
        if val:
            return val
        _, otsu = cv2.threshold(resized, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        val, _, _ = detector.detectAndDecode(otsu)
        if val:
            return val

    # Fallback sweep: sharpen edges and test fixed thresholds for faint/noisy scans.
    sharpen_kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=np.float32)
    thresholds = (95, 115, 130, 150)

    for scale in (2, 5, 6):
        cubic = cv2.resize(padded, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
        nearest = cv2.resize(padded, None, fx=scale, fy=scale, interpolation=cv2.INTER_NEAREST)
        sharp = cv2.filter2D(cubic, -1, sharpen_kernel)

        candidates = [nearest, sharp]
        for t in thresholds:
            _, th = cv2.threshold(cubic, t, 255, cv2.THRESH_BINARY)
            candidates.append(th)

        for candidate in candidates:
            val, _, _ = detector.detectAndDecode(candidate)
            if val:
                return val

    return None


def cell_has_qr(gray_crop: np.ndarray, min_dark_ratio: float = 0.08) -> bool:
    """Heuristically detect whether a grid cell contains ink rather than blank paper.

    This avoids wasting decode attempts on trailing empty slots on partial final sheets.
    """
    return float(np.mean(gray_crop < 140)) >= min_dark_ratio


def decode_sheet(
    image_path: Path,
    sheet_index: int,
    rows: int = 6,
    cols: int = 4,
    grid_top_ratio: float = 0.039,
    grid_bottom_ratio: float = 0.942,
    grid_left_ratio: float = 0.041,
    grid_right_ratio: float = 0.961,
) -> dict[int, tuple[int, str]]:
    """Extract and decode QR chunks from one sheet image.

    Returns a mapping of `chunk_index -> (total_chunks, base64_payload)`.
    """
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    h, w = gray.shape

    # Compute approximate row/column boundaries using normalized page ratios so the
    # script works across different scan resolutions of the same A4 template.
    row_edges = np.linspace(int(h * grid_top_ratio), int(h * grid_bottom_ratio), rows + 1, dtype=int)
    col_edges = np.linspace(int(w * grid_left_ratio), int(w * grid_right_ratio), cols + 1, dtype=int)

    detector = cv2.QRCodeDetector()
    chunks: dict[int, tuple[int, str]] = {}
    failed: list[int] = []

    cells_per_sheet = rows * cols
    for r in range(rows):
        for c in range(cols):
            slot_idx = sheet_index * cells_per_sheet + r * cols + c + 1

            y1 = max(0, row_edges[r] - 5)
            # Trim the "#NNN / MMM" caption underneath each QR code so it doesn't interfere.
            y2 = min(h, row_edges[r + 1] - 12)
            x1 = max(0, col_edges[c] - 5)
            x2 = min(w, col_edges[c + 1] + 5)
            if y2 <= y1 or x2 <= x1:
                continue

            base_crop = gray[y1:y2, x1:x2]
            if not cell_has_qr(base_crop):
                continue

            decoded = decode_qr_crop(detector, base_crop)
            if not decoded:
                # Retry with slightly shifted crop margins if a border was clipped.
                for pad_y, pad_x in ((0, 0), (10, 10), (-5, -5)):
                    yy1 = max(0, row_edges[r] - pad_y)
                    yy2 = min(h, row_edges[r + 1] - 12)
                    xx1 = max(0, col_edges[c] - pad_x)
                    xx2 = min(w, col_edges[c + 1] + pad_x)
                    decoded = decode_qr_crop(detector, gray[yy1:yy2, xx1:xx2])
                    if decoded:
                        break

            if not decoded:
                failed.append(slot_idx)
                continue

            # Each QR encodes UTF-8 "Index/Total|Base64".
            header, b64_data = decoded.split("|", 1)
            idx_str, total_str = header.split("/", 1)
            chunks[int(idx_str)] = (int(total_str), b64_data)

    print(
        f"[{image_path.name}] decoded {len(chunks)} chunks"
        + (f", failed slots: {failed}" if failed else ""),
        file=sys.stderr,
    )
    return chunks


def recover_file(sheet_paths: list[Path], output_dir: Path, rows: int = 6, cols: int = 4) -> Path:
    """Reassemble all decoded QR chunks, unpack the header, verify SHA-256, and save."""
    all_chunks: dict[int, str] = {}
    expected_total: int | None = None

    for sheet_index, path in enumerate(sheet_paths):
        sheet_chunks = decode_sheet(path, sheet_index=sheet_index, rows=rows, cols=cols)
        for idx, (total, b64_data) in sheet_chunks.items():
            expected_total = total
            all_chunks[idx] = b64_data

    if expected_total is None:
        raise RuntimeError("No QR chunks could be decoded.")

    # Fail early if any chunk in 1..N is missing so we don't silently corrupt output.
    missing = [i for i in range(1, expected_total + 1) if i not in all_chunks]
    if missing:
        raise RuntimeError(f"Missing chunks ({len(missing)}): {missing}")

    stream = b"".join(base64.b64decode(all_chunks[i]) for i in range(1, expected_total + 1))

    # Binary header format:
    #   [32B SHA-256] [1B Flags: 0=Raw, 1=GZip] [2B LE NameLen] [UTF-8 Name]
    expected_sha256 = stream[:32].hex().lower()
    flag = stream[32]
    name_len = struct.unpack("<H", stream[33:35])[0]
    orig_name = os.path.basename(stream[35 : 35 + name_len].decode("utf-8"))
    payload = stream[35 + name_len :]

    if flag == 1:
        data = gzip.decompress(payload)
    elif flag == 0:
        data = payload
    else:
        raise ValueError(f"Unsupported compression flag: {flag}")

    actual_sha256 = hashlib.sha256(data).hexdigest().lower()
    if actual_sha256 != expected_sha256:
        raise ValueError(f"SHA-256 mismatch! expected={expected_sha256} actual={actual_sha256}")

    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / orig_name
    out_path.write_bytes(data)
    return out_path


def main() -> None:
    silence_opencv_logs()
    parser = argparse.ArgumentParser(description="Decode QR backup sheets with OpenCV.")
    parser.add_argument("sheets", nargs="+", type=Path, help="Sheet images in order")
    parser.add_argument("-o", "--output-dir", type=Path, default=Path("."), help="Output directory")
    parser.add_argument("--rows", type=int, default=6, help="QR grid rows per sheet")
    parser.add_argument("--cols", type=int, default=4, help="QR grid columns per sheet")
    args = parser.parse_args()

    out_path = recover_file(args.sheets, args.output_dir, rows=args.rows, cols=args.cols)
    print(f"Recovered {out_path} ({out_path.stat().st_size} bytes, SHA-256 verified)")


if __name__ == "__main__":
    main()
