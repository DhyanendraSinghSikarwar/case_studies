"""Gets the search log (18 MB) that the Wikimedia Foundation published for its data analyst hiring task in 2016.

It is not copied into this project, because its page does not state a licence.
"""
import hashlib
import sys
import urllib.request
from pathlib import Path

URL = ("https://raw.githubusercontent.com/wikimedia-research/Discovery-Hiring-Analyst-2016/"
       "master/events_log.csv.gz")
SHA256 = "96d39ba8d1f4f9c2e74ade9dcc02e131c48e130d65429bf3047e16a67a1e3c87"
TARGET = Path(__file__).resolve().parent / "data" / "raw" / "events_log.csv.gz"


def main():
    if not TARGET.exists():
        TARGET.parent.mkdir(parents=True, exist_ok=True)
        print("Downloading 18 MB ...")
        urllib.request.urlretrieve(URL, TARGET)
    if hashlib.sha256(TARGET.read_bytes()).hexdigest() != SHA256:
        sys.exit("The file differs from the one this project was built on, so the numbers may not match.")
    print("Data is ready:", TARGET)


if __name__ == "__main__":
    main()
