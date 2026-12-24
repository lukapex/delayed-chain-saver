# Delayed Option Chain Saver

Small standalone command-line tool that saves publicly available **delayed** option-chain snapshots for SPX and NDX to plain local CSV files.

> **Disclaimer / terms:** This is an unofficial, unaffiliated utility provided as-is with no warranty. It does not host or redistribute market data; it only downloads data from a public endpoint to your own computer for personal, non-commercial testing use. You are responsible for checking and complying with the data provider's website terms and market-data policies. Do not redistribute or use the saved data commercially. If you need production/reliable data, use a licensed data provider or your broker's API.

## Requirements

- Python 3.9 or newer (standard library only — no `pip install` needed)

## Usage

Save one snapshot to a folder:

```bash
python3 delayed_chain_saver.py --out ~/gex-data --once
```

Keep saving every 5 minutes:

```bash
python3 delayed_chain_saver.py --out ~/gex-data --interval 300
```

Options:

```text
--out FOLDER        output folder (required)
--roots SPX,NDX     roots to save (default: SPX,NDX)
--interval SECONDS  seconds between snapshots (default 300)
--once              save one snapshot and exit
--timeout SECONDS   HTTP timeout (default 45)
```

## Output layout

```text
<out>/
  SPX/latest.csv
  SPX/YYYYMMDD_HHMM.csv.gz
  NDX/latest.csv
  NDX/YYYYMMDD_HHMM.csv.gz
```

Each CSV looks like:

```csv
# _SPX spot=6900.5 utc=2026-11-07 15:30:00 spotutc=2026-11-07 15:30:00 iv30=14.2
option,oi,gamma,iv,delta,volume
SPXW261114C06900000,5000,0.012,0.14,0.51,1200
SPXW261114P06900000,8000,0.013,0.15,-0.49,2000
```

Rows: OCC-style option symbol, open interest, gamma, implied volatility (decimal), delta, volume. Times are UTC.

## Optional: build a single executable

```bash
pip install pyinstaller
pyinstaller --onefile delayed_chain_saver.py
```

## License

MIT — see `LICENSE`.
