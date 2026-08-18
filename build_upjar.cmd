@echo off
rem Rebuild dist\upjar.exe from run_upjar.py and _upjar.sh.
rem Usage: build_upjar.cmd   (run from this folder)
rem Change "3.12" below if you use a different Python version.

cd /d "%~dp0"
py -3.12 -m PyInstaller upjar.spec --noconfirm
if errorlevel 1 (
    echo.
    echo Build failed. Check the output above.
    exit /b 1
)
echo.
echo Done: %~dp0dist\upjar.exe
