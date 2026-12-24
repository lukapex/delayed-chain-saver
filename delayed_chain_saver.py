#!/usr/bin/env python3
"""
Delayed Option Chain Saver
Saves public delayed option-chain snapshots (SPX / NDX) from Cboe's delayed quotes
endpoint into plain CSV files for local, personal use.

Output layout:
    <out>/
      SPX/latest.csv
      SPX/YYYYMMDD_HHMM.csv.gz
      NDX/latest.csv
      NDX/YYYYMMDD_HHMM.csv.gz

CSV layout:
    # _SPX spot=6900.5 utc=2026-11-07 15:30:00 spotutc=2026-11-07 15:30:00 iv30=14.2
    option,oi,gamma,iv,delta,volume
    SPXW261114C06900000,5000,0.012,0.14,0.51,1200
    ...

No third-party Python packages required (stdlib only).
The user is responsible for how they obtain and use this data and for complying
with the data provider's terms. Not affiliated with or endorsed by Cboe.
"""
import argparse
import datetime as dt
import gzip
import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE_URL = "https://cdn-api.cboe.com/api/global/delayed_quotes/options/_{root}.json"
HEADERS = {
    "Referer": "https://www.cboe.com/delayed_quotes/",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json,text/plain,*/*",
}


def fmt(v):
    try:
        f = float(v)
    except (TypeError, ValueError):
        return "0"
    if f == int(f) and abs(f) < 1e15:
        return str(int(f))
    return repr(round(f, 8))


def fetch_json(root, timeout=45):
    url = BASE_URL.format(root=root)
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def build_csv(root, payload):
    data = payload.get("data") or {}
    opts = data.get("options") or []
    if not isinstance(opts, list) or not opts:
        raise ValueError("no options in response")
    spot = data.get("current_price")
    if spot is None:
        spot = data.get("close")
    if spot is None:
        raise ValueError("no spot price in response")
    iv30 = data.get("iv30", 0) or 0
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    head = f"# _{root} spot={fmt(spot)} utc={now} spotutc={now} iv30={fmt(iv30)}\n"
    lines = ["option,oi,gamma,iv,delta,volume"]
    for o in opts:
        if not isinstance(o, dict):
            continue
        sym = str(o.get("option") or "").strip().upper()
        if not sym:
            continue
        lines.append(",".join([
            sym,
            fmt(o.get("open_interest", 0)),
            fmt(o.get("gamma", 0)),
            fmt(o.get("iv", 0)),
            fmt(o.get("delta", 0)),
            fmt(o.get("volume", 0)),
        ]))
    return head + "\n".join(lines) + "\n"


def write_snapshot(out_dir, root, csv_text):
    folder = os.path.join(out_dir, root)
    os.makedirs(folder, exist_ok=True)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d_%H%M")
    ts_path = os.path.join(folder, f"{stamp}.csv.gz")
    latest_path = os.path.join(folder, "latest.csv")
    tmp = ts_path + ".tmp"
    with gzip.open(tmp, "wt", encoding="utf-8") as f:
        f.write(csv_text)
    os.replace(tmp, ts_path)
    tmp = latest_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(csv_text)
    os.replace(tmp, latest_path)
    return folder


def one_cycle(out_dir, roots, timeout=45):
    ok = 0
    for root in roots:
        try:
            payload = fetch_json(root, timeout=timeout)
            csv_text = build_csv(root, payload)
            folder = write_snapshot(out_dir, root, csv_text)
            rows = csv_text.count("\n") - 2
            print(f"[{root}] saved {rows} rows -> {folder}", flush=True)
            ok += 1
        except Exception as ex:
            print(f"[{root}] error: {ex}", flush=True)
    return ok


def main():
    ap = argparse.ArgumentParser(description="Save public delayed option chains (SPX/NDX) to local CSV snapshots.")
    ap.add_argument("--out", required=True, help="output folder, e.g. ~/Documents/ORB & Flow/gex or ~/gex-data")
    ap.add_argument("--roots", default="SPX,NDX", help="comma separated roots: SPX,NDX (default both)")
    ap.add_argument("--interval", type=int, default=300, help="seconds between snapshots (default 300)")
    ap.add_argument("--once", action="store_true", help="save one snapshot and exit")
    ap.add_argument("--timeout", type=int, default=45, help="HTTP timeout seconds")
    args = ap.parse_args()
    out_dir = os.path.abspath(os.path.expanduser(args.out))
    roots = [r.strip().upper().lstrip("_") for r in args.roots.split(",") if r.strip()]
    roots = [r for r in roots if r in ("SPX", "NDX")]
    if not roots:
        ap.error("roots must be SPX and/or NDX")
    while True:
        one_cycle(out_dir, roots, args.timeout)
        if args.once:
            return 0
        try:
            time.sleep(max(30, args.interval))
        except KeyboardInterrupt:
            return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
