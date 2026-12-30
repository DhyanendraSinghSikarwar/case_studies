"""Gets the raw click data and saves it as data/raw/events.parquet (17 MB).

The data is NOT included in this project, because its owners do not state an open licence.
This script fetches a public copy. If that copy disappears, use the Kaggle route in the README.
"""
import hashlib
import sys
import urllib.request
from pathlib import Path

URL = ("https://github.com/everyinfra/ecommerce-electronics-user-events-dataset"
       "/releases/download/v2026.12/events.parquet")
SHA256 = "e66e7f9f275e4183d7890fd304f05b6dd966a2119d80afcd096e140cdb5a1e95"
TARGET = Path(__file__).resolve().parent / "data" / "raw" / "events.parquet"


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if TARGET.exists() and fingerprint(TARGET) == SHA256:
        print("Data is already here.")
        return
    if (TARGET.parent / "events.csv").exists():
        print("Found events.csv from Kaggle, so nothing to download.")
        return
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    print("Downloading 17 MB ...")
    urllib.request.urlretrieve(URL, TARGET)
    if fingerprint(TARGET) != SHA256:
        # A different file would give different answers, so stop here instead of carrying on.
        TARGET.unlink()
        sys.exit("The file is not the one this project was built on. Use the Kaggle route in the README.")
    print("Saved", TARGET)


if __name__ == "__main__":
    main()
