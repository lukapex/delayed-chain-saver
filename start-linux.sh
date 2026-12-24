#!/bin/sh
DIR="$(cd "$(dirname "$0")" && pwd)"
OUT="$HOME/Documents/ORB & Flow/gex"
mkdir -p "$OUT"
printf '\n============================================================\n'
printf ' Delayed Chain Saver - KEEP THIS TERMINAL OPEN while trading.\n'
printf ' It saves a new snapshot every 5 minutes to:\n  %s\n' "$OUT"
printf ' Press Ctrl+C to stop.\n'
printf '============================================================\n\n'
exec "$DIR/delayed-chain-saver" --out "$OUT" --interval 300
