# Delayed Chain Saver — simple setup (Windows & Linux)

This tiny program saves public delayed option-chain snapshots (SPX and NDX) to your computer every 5 minutes. Your GEX indicator reads those files and draws the levels.

> **Disclaimer / terms:** Unofficial, unaffiliated tool, provided as-is with no warranty. It does not host or redistribute market data; it only downloads data from a public endpoint to your own computer for personal, non-commercial testing use. You are responsible for complying with the data provider's website terms and market-data policies. Do not redistribute the data or use it commercially. For production data use a licensed provider or your broker API.

---

## WINDOWS — do exactly this

1. Go to the Releases page: **https://github.com/lukapex/delayed-chain-saver/releases/latest**
2. Click **`delayed-chain-saver-windows.zip`** to download it.
3. Open your **Downloads** folder. Right-click **`delayed-chain-saver-windows.zip`** → **Extract All...** → click **Extract**.
4. Open the extracted folder. **Double-click `Start-Windows.bat`**.
   - If Windows shows a blue popup ("Windows protected your PC"), click **More info** → **Run anyway**. (The tool is unsigned.)
5. A black window opens and prints lines like `[SPX] saved ... rows` and `[NDX] saved ... rows`.
   **Leave this black window open (you can minimize it).** It saves a new snapshot every 5 minutes. If you close it, saving stops.
6. Open your chart, open **GEX Levels** indicator settings:
   - **Data** tab → **Data source** = **`Local folder (ORB & Flow Data Fetcher / your broker)`**
   - **Local folder** = leave **EMPTY** (it automatically uses `Documents\ORB & Flow\gex` — the same folder `Start-Windows.bat` writes to)
   - **Refresh (minutes)** = **5**
7. Done. Walls, zero gamma, profile and history will appear and update every few minutes.

**Next day:** just double-click `Start-Windows.bat` again.

**Start automatically with Windows (optional):**
1. Press **Win + R**, type `shell:startup`, press Enter.
2. Right-click `Start-Windows.bat` → **Create shortcut** → move the shortcut into the Startup folder that opened.

---

## LINUX — do exactly this

1. Go to the Releases page: **https://github.com/lukapex/delayed-chain-saver/releases/latest**
2. Download **`delayed-chain-saver-linux.tar.gz`** (it goes to `~/Downloads`).
3. Open a terminal and run these 3 lines (copy-paste each, press Enter):
```bash
mkdir -p ~/delayed-chain-saver
tar -xzf ~/Downloads/delayed-chain-saver-linux.tar.gz -C ~/delayed-chain-saver
chmod +x ~/delayed-chain-saver/delayed-chain-saver ~/delayed-chain-saver/start-linux.sh
```
4. Start it:
```bash
~/delayed-chain-saver/start-linux.sh
```
   **Leave this terminal open** (or minimize it). It saves a new snapshot every 5 minutes. Press `Ctrl+C` or close the terminal to stop.
5. Open your chart, open **GEX Levels** indicator settings:
   - **Data** tab → **Data source** = **`Local folder (ORB & Flow Data Fetcher / your broker)`**
   - **Local folder** = leave **EMPTY** (it uses `~/Documents/ORB & Flow/gex` in your Wine prefix / Documents — the same folder the script writes to)
   - **Refresh (minutes)** = **5**
6. Done. Walls, zero gamma, profile and history will appear and update every few minutes.

**Next day:** run step 4 again.

**Start automatically on login (optional):**
```bash
mkdir -p ~/.config/autostart
cat > ~/.config/autostart/delayed-chain-saver.desktop <<EOF2
[Desktop Entry]
Type=Application
Name=Delayed Chain Saver
Exec=$HOME/delayed-chain-saver/start-linux.sh
X-GNOME-Autostart-enabled=true
EOF2
```

---

## If something does not work

- **Black window shows an error / nothing saved:** check your internet connection and run it again; the endpoint may temporarily be slow. Wait 1 minute and run again.
- **Windows SmartScreen warning:** click **More info → Run anyway**.
- **Indicator shows "no file yet" / no levels:** check that `Documents\ORB & Flow\gex\SPX\latest.csv` and `...\NDX\latest.csv` exist (Linux: inside the ATAS Wine prefix `drive_c/users/<user>/Documents/ORB & Flow/gex/`). If you used a different `--out`, put the same path into **Local folder** in the indicator settings.
- **Indicator shows stale data:** the black window/terminal was closed — start it again.
- **Two copies running:** close extra black windows/terminals first.
- **Change how often it saves:** edit `--interval 300` (seconds) in `Start-Windows.bat` / `start-linux.sh` (300 = 5 minutes).

---

## Advanced: run from source (Python 3.9+, no `pip install`)

```bash
# Linux / macOS
python3 delayed_chain_saver.py --out ~/gex-data --interval 300

# Windows (PowerShell / cmd)
py delayed_chain_saver.py --out "%USERPROFILE%\Documents\ORB & Flow\gex" --interval 300
```

Options:

```text
--out FOLDER        output folder (required)
--roots SPX,NDX     roots to save (default: SPX,NDX)
--interval SECONDS  seconds between snapshots (default 300)
--once              save one snapshot and exit
--timeout SECONDS   HTTP timeout (default 45)
```

## License

MIT — see `LICENSE`.
