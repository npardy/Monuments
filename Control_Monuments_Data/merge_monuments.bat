@echo off
title Monument Data Merger - NAD27 and NAD83
echo.
echo ============================================================
echo           Monument Data Merger - NAD27 and NAD83
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

REM Check if required Python libraries are installed
echo Checking required Python libraries...
python -c "import pandas" >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo pandas library not found. Installing...
    pip install pandas openpyxl
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Failed to install required libraries!
        echo Please run: pip install pandas openpyxl
        pause
        exit /b 1
    )
)

python -c "import openpyxl" >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo openpyxl library not found. Installing...
    pip install openpyxl
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Failed to install openpyxl!
        echo Please run: pip install openpyxl
        pause
        exit /b 1
    )
)

echo.
echo Starting merge process...
echo.

REM Run the Python script
python merge_monuments.py

REM Check if the script ran successfully
if %errorlevel% equ 0 (
    echo.
    echo Process completed successfully!
) else (
    echo.
    echo ERROR: The merge process failed!
)

echo.
pause
