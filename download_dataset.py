#!/usr/bin/env python3
"""
Helper script to download NSL-KDD dataset files.
The NSL-KDD dataset is publicly available from:
https://www.unb.ca/cic/datasets/nsl-kdd.html
"""

import urllib.request
import os
from pathlib import Path
import zipfile

DATASET_DIR = Path('dataset')
DATASET_DIR.mkdir(parents=True, exist_ok=True)

# NSL-KDD dataset URLs (from official CIC repository)
URLS = {
    'KDDTrain+': 'https://www.unb.ca/cic/datasets/nsl-kdd/KDDTrain+.txt',
    'KDDTest+': 'https://www.unb.ca/cic/datasets/nsl-kdd/KDDTest+.txt',
}

def download_file(url, filename):
    """Download a file from URL to local directory."""
    file_path = DATASET_DIR / filename
    
    if file_path.exists():
        print(f"✓ {filename} already exists. Skipping download.")
        return
    
    print(f"Downloading {filename}...")
    try:
        urllib.request.urlretrieve(url, file_path)
        print(f"✓ Downloaded {filename}")
    except Exception as e:
        print(f"✗ Failed to download {filename}: {e}")

def main():
    print("NSL-KDD Dataset Acquisition Helper")
    print("====================================\n")
    
    for name, url in URLS.items():
        download_file(url, f"{name}.txt")
    
    print("\n✓ Dataset acquisition complete!")
    print(f"Files are located in: {DATASET_DIR.resolve()}")

if __name__ == '__main__':
    main()
