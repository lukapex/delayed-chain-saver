# Delayed Option Chain Saver

Small standalone command-line tool that saves publicly available **delayed** option-chain snapshots for SPX and NDX to plain local CSV files.

> **Disclaimer / terms:** This is an unofficial, unaffiliated utility provided as-is with no warranty. It does not host or redistribute market data; it only downloads data from a public endpoint to your own computer for personal, non-commercial testing use. You are responsible for checking and complying with the data provider's website terms and market-data policies. Do not redistribute or use the saved data commercially. If you need production/reliable data, use a licensed data provider or your broker's API.

## Download (no Python needed)

Prebuilt binaries are attached to the GitHub **Releases** page:

- **Windows**: `delayed-chain-saver.exe`
- **Linux**: `delayed-chain-saver`

### Windows — quick start

1. Open Releases, download `delayed-chain-saver.exe` into its own folder, e.g. `C:\gex-saver\`.
   (Unsigned exe: Windows SmartScreen may show a warning — "More info" → "Run anyway".)
2. Open **Command Prompt** or **PowerShell** in that folder and run (path example for GEX Levels default folder):
```powershell
.\delayed-chain-saver.exe --out "%USERPROFILE%\Documents\ORB & Flow\gex" --interval 300
```
   For a single snapshot add `--once`. Keep the window open to keep saving every 5 minutes.
3. To auto-start with Windows: press `Win+R` → `shell:startup`, create a shortcut to `delayed-chain-saver.exe` with the arguments above (Target: `"C:\gex-saver\delayed-chain-saver.exe" --out "%USERPROFILE%\Documents\ORB & Flow\gex" --interval 300`).

### Linux — quick start

1. Open Releases, download `delayed-chain-saver` into e.g. `~/gex-saver/`, then make it executable:
```bash
chmod +x ~/gex-saver/delayed-chain-saver
```
2. Run it (path example for GEX Levels default folder):
```bash
~/gex-saver/delayed-chain-saver --out "$HOME/Documents/ORB & Flow/gex" --interval 300
```
   For a single snapshot add `--once`. To run in the background: add `&` or `nohup ... >/dev/null 2>&1 &`.
3. Autostart (XDG autostart): create `~/.config/autostart/delayed-chain-saver.desktop`:
```ini
[Desktop Entry]
Type=Application
Name=Delayed Chain Saver
Exec=/home/YOUR_USER/gex-saver/delayed-chain-saver --out "/home/YOUR_USER/Documents/ORB & Flow/gex" --interval 300
X-GNOME-Autostart-enabled=true
```

## Run from source (Python 3.9+, stdlib only — no `pip install`)

Linux / macOS:
```bash
python3 delayed_chain_saver.py --out ~/gex-data --interval 300
```
Windows (Command Prompt / PowerShell):
```powershell
py delayed_chain_saver.py --out "%USERPROFILE%\Documents\ORB & Flow\gex" --interval 300
```
Options (same for binary and script):

```text
--out FOLDER        output folder (required)
--roots SPX,NDX     roots to save (default: SPX,NDX)
--interval SECONDS  seconds between snapshots (default 300)
--once              save one snapshot and exit
--timeout SECONDS   HTTP timeout (default 45)
```

## Using the saved files

- The tool writes `SPX/latest.csv`, `NDX/latest.csv` and timestamped `YYYYMMDD_HHMM.csv.gz` snapshots into the `--out` folder.
- In your charting indicator set **Data source = Local folder** and point it at that same folder (leave the folder field empty if you used the default `Documents/ORB & Flow/gex` path). The indicator reads the newest snapshot, reprices levels with the live futures price, and uses the timestamped snapshots for session history/heatmap/wall gaps.
- Keep the saver running during the session; set the indicator Refresh to 1–5 minutes (the indicator re-reads the folder every minute in Local folder mode).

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
