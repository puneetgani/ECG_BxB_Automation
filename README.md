# ECG beat-by-beat automation

[![Python](https://img.shields.io/badge/python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)

Python utilities for preparing ECG recordings and building simple synthetic test signals for beat-by-beat work, including helpers aimed at PhysioNet-style MIT-BIH records.

## Overview

The scripts standardize chunked ECG samples (30-second windows resampled to 512 Hz and normalized), download selected MIT-BIH Normal Sinus Rhythm records from PhysioNet, parse rhythm annotation dumps into a table, and generate noisy or spiky synthetic traces. Datasets themselves are not in this repository.

`parctice.py` is a small standalone practice snippet (finding a three-number sum) and is not part of the ECG pipeline.

## Features

- `inputStandardization.py` — infer a sampling rate from a 30-second chunk, resample to 512 Hz, normalize to \([-1, 1]\)
- `pureNSR.py` — download selected MIT-BIH `.atr` / `.dat` / `.hea` files from PhysioNet into `mitdb/pureNSR`
- `2dmatrix.py` — parse rhythm annotation text into a per-record table
- `testDataGeneration.py` — add Gaussian noise at a chosen SNR and optional spikes for test traces

## Tech stack

Python, NumPy, SciPy, matplotlib, pandas, BeautifulSoup, tqdm, urllib.

## Project structure

```
.
├── inputStandardization.py
├── testDataGeneration.py
├── pureNSR.py
├── 2dmatrix.py
└── parctice.py              # unrelated practice script
```

## Setup

**Prerequisites:** Python 3 with pip. A network connection is required if you use `pureNSR.py` to fetch PhysioNet files.

```bash
git clone https://github.com/puneetgani/ECG_BxB_Automation.git
cd ECG_BxB_Automation
python -m venv .venv
source .venv/bin/activate
pip install numpy scipy matplotlib pandas beautifulsoup4 tqdm
```

No API keys are required.

## Usage

```bash
# Fetch a subset of MIT-BIH records (writes under mitdb/pureNSR, not committed)
python pureNSR.py

# Other scripts are imported or run as modules; they expect local signal arrays
# or annotation text files that you supply yourself.
python testDataGeneration.py
```

## Data & models

Recordings and derived dumps are **not** included (including `mitdb/`, `raw_data/`, `input/`, `testData/`, `ekgalldb.zip`, and CSV/text annotation exports). Typical sources:

- [MIT-BIH Arrhythmia Database](https://physionet.org/content/mitdb/) on PhysioNet
- Related PhysioNet sets such as the MIT-BIH Atrial Fibrillation Database (AFDB) and the MIT-BIH Noise Stress Test Database (NSTDB), if you use those locally

`pureNSR.py` downloads from `https://www.physionet.org/physiobank/database/mitdb/`.

## Disclaimer

This project is for research and engineering experiments only. It is **not** a medical device and is **not for clinical use**. Do not use it to diagnose or treat patients.


Created by [Puneet Gani](https://github.com/puneetgani).
