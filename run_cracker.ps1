# PDF Cracker Toolkit - PowerShell Launcher
# Run this script to start the PDF password cracker

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "PDF CRACKER TOOLKIT" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "Error: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python and try again" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if PDF file exists
if (-not (Test-Path "CASHAPP TRANSFER SAUCE 2025.pdf")) {
    Write-Host "Error: PDF file not found" -ForegroundColor Red
    Write-Host "Please ensure 'CASHAPP TRANSFER SAUCE 2025.pdf' is in this directory" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "PDF file found: CASHAPP TRANSFER SAUCE 2025.pdf" -ForegroundColor Green
Write-Host ""

# Check for wordlists and run appropriate cracker
if (Test-Path "rockyou.txt") {
    Write-Host "RockYou wordlist found!" -ForegroundColor Yellow
    Write-Host "Running optimizer first..." -ForegroundColor Yellow
    python rockyou_optimizer.py
    Write-Host ""
    Write-Host "Starting advanced cracker with RockYou wordlist..." -ForegroundColor Green
    python advanced_pdf_cracker.py
} elseif (Test-Path "rockyou_sample.txt") {
    Write-Host "Using optimized RockYou wordlist..." -ForegroundColor Green
    python advanced_pdf_cracker.py
} elseif (Test-Path "mutated_wordlist.txt") {
    Write-Host "Using mutated wordlist..." -ForegroundColor Green
    python advanced_pdf_cracker.py
} else {
    Write-Host "Using basic wordlist..." -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Options:" -ForegroundColor Cyan
    Write-Host "1. Run basic cracker" -ForegroundColor White
    Write-Host "2. Generate password variations first" -ForegroundColor White
    Write-Host "3. Run setup script" -ForegroundColor White
    Write-Host "4. Exit" -ForegroundColor White
    Write-Host ""
    
    $choice = Read-Host "Enter your choice (1-4)"
    
    switch ($choice) {
        "1" {
            Write-Host "Starting basic cracker..." -ForegroundColor Green
            python advanced_pdf_cracker.py
        }
        "2" {
            Write-Host "Generating password variations..." -ForegroundColor Yellow
            python password_mutator.py
            Write-Host ""
            Write-Host "Starting cracker with variations..." -ForegroundColor Green
            python advanced_pdf_cracker.py
        }
        "3" {
            Write-Host "Running setup script..." -ForegroundColor Yellow
            python setup.py
        }
        default {
            Write-Host "Exiting..." -ForegroundColor Yellow
            exit 0
        }
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Cracking completed!" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Read-Host "Press Enter to exit"
