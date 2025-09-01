@echo off
echo ========================================
echo PDF CRACKER TOOLKIT
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python and try again
    pause
    exit /b 1
)

REM Check if PDF file exists
if not exist "CASHAPP TRANSFER SAUCE 2025.pdf" (
    echo Error: PDF file not found
    echo Please ensure "CASHAPP TRANSFER SAUCE 2025.pdf" is in this directory
    pause
    exit /b 1
)

echo PDF file found: CASHAPP TRANSFER SAUCE 2025.pdf
echo.

REM Check for RockYou wordlist
if exist "rockyou.txt" (
    echo RockYou wordlist found!
    echo Running optimizer first...
    python rockyou_optimizer.py
    echo.
    echo Starting advanced cracker with RockYou wordlist...
    python advanced_pdf_cracker.py
) else if exist "rockyou_sample.txt" (
    echo Using optimized RockYou wordlist...
    python advanced_pdf_cracker.py
) else if exist "mutated_wordlist.txt" (
    echo Using mutated wordlist...
    python advanced_pdf_cracker.py
) else (
    echo Using basic wordlist...
    echo.
    echo Options:
    echo 1. Run basic cracker
    echo 2. Generate password variations first
    echo 3. Exit
    echo.
    set /p choice="Enter your choice (1-3): "
    
    if "%choice%"=="1" (
        python advanced_pdf_cracker.py
    ) else if "%choice%"=="2" (
        echo Generating password variations...
        python password_mutator.py
        echo.
        echo Starting cracker with variations...
        python advanced_pdf_cracker.py
    ) else (
        echo Exiting...
        exit /b 0
    )
)

echo.
echo ========================================
echo Cracking completed!
echo ========================================
pause
