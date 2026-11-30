#!/usr/bin/env python3
"""Download NOAA Sea Level Rise Viewer extent rasters for Santa Cruz, CA.

Geography: CA Central (Santa Cruz, Monterey, San Luis Obispo).
Source page (checked 2026-11-30): https://coast.noaa.gov/slrdata/Extent_Rasters/CA/
URL list: https://coast.noaa.gov/slrdata/Extent_Rasters/CA/URLlist_CA.txt

IMPORTANT: these are single-value, ocean-connected EXTENT rasters only.
NOAA states they "do not contain depth information". Use them to validate
your own bathtub model on extent agreement, not depth.

Metric scenarios in the plan are +0.5 / +1 / +2 m above MHHW. NOAA steps
are 0.5 ft, so the nearest equivalents are:
    +0.5 m (1.64 ft) -> 1.5 ft
    +1   m (3.28 ft) -> 3.0 ft
    +2   m (6.56 ft) -> 6.5 ft
Plus 0.0 ft as the present-day / MHHW baseline. Record that approximation
in your QA notes.

Usage:
    python scripts/download_noaa_slr.py
    python scripts/download_noaa_slr.py --out data_raw/noaa_slr
"""
import argparse
import os
import sys
import urllib.request

BASE = "https://chs.coast.noaa.gov/htdata/Inundation/SLR/BulkDownload/Extent_Rasters/CA/"

# (NOAA feet, plan scenario label)
FILES = [
    ("0_0", "0.0 ft — present day / MHHW baseline"),
    ("1_5", "1.5 ft — nearest NOAA step to +0.5 m"),
    ("3_0", "3.0 ft — nearest NOAA step to +1 m"),
    ("6_5", "6.5 ft — nearest NOAA step to +2 m"),
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="data_raw/noaa_slr",
                        help="output folder (default: data_raw/noaa_slr)")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    for suffix, label in FILES:
        filename = f"CA_Central_connectRaster_{suffix}.tif"
        url = BASE + filename
        dest = os.path.join(args.out, filename)
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            print(f"SKIP (already present): {filename}  [{label}]")
            continue
        print(f"Downloading {filename}  [{label}]")
        try:
            urllib.request.urlretrieve(url, dest)
        except Exception as exc:  # noqa: BLE001 - report and keep going
            print(f"FAILED: {url}: {exc}", file=sys.stderr)
            if os.path.exists(dest):
                os.remove(dest)
            continue
        size_mb = os.path.getsize(dest) / 1_000_000
        print(f"  saved {dest} ({size_mb:.1f} MB)")
    print("Done. Log these files in data-log.csv with today's date, "
          "datum MHHW, and source NOAA SLR Viewer.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
