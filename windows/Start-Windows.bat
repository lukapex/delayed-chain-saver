@echo off
setlocal
set "OUT=%USERPROFILE%\Documents\ORB & Flow\gex"
if not exist "%OUT%" mkdir "%OUT%"
echo.
echo ============================================================
echo  Delayed Chain Saver - KEEP THIS WINDOW OPEN while trading.
echo  It saves a new snapshot every 5 minutes to:
echo  %OUT%
echo  Close this window (or press Ctrl+C) to stop.
echo ============================================================
echo.
"%~dp0delayed-chain-saver.exe" --out "%OUT%" --interval 300
echo.
echo Stopped. Press any key to close this window.
pause >nul
