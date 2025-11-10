@echo off
REM Monument Map Viewer - Local Web Server
REM This batch file starts a local web server and opens the monument map in your browser

echo ========================================
echo Monument Map Viewer
echo ========================================
echo.
echo Starting local web server...
echo.
echo The map will open in your default browser.
echo Press Ctrl+C to stop the server when done.
echo.
echo ========================================
echo.

REM Start Python HTTP server and open browser
start http://localhost:8000/monument_map.html
python -m http.server 8000

pause
