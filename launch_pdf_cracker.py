"""
PDF Cracker Launcher
Run this from the project root to launch the PDF cracker toolkit
"""

import os
import sys
import subprocess
from pathlib import Path

def main():
    print("=" * 60)
    print("PDF CRACKER TOOLKIT LAUNCHER")
    print("=" * 60)
    
    # Check if toolkit directory exists
    toolkit_dir = Path("pdf_cracker_toolkit")
    if not toolkit_dir.exists():
        print("Error: pdf_cracker_toolkit directory not found!")
        print("Please ensure the toolkit is properly organized.")
        return
    
    # Check for RockYou wordlist in project root
    rockyou_files = [
        "rockyou.txt",
        "rockyou-50.txt", 
        "rockyou-75.txt",
        "rockyou.txt.gz",
        "rockyou-50.txt.gz"
    ]
    
    found_rockyou = None
    for filename in rockyou_files:
        if Path(filename).exists():
            found_rockyou = filename
            break
    
    if found_rockyou:
        print(f"Found RockYou wordlist: {found_rockyou}")
        print("Moving to toolkit directory...")
        
        # Move RockYou to toolkit
        source = Path(found_rockyou)
        destination = toolkit_dir / found_rockyou
        source.rename(destination)
        print(f"Moved {found_rockyou} to toolkit directory")
    
    # Change to toolkit directory
    os.chdir(toolkit_dir)
    print(f"Changed to directory: {os.getcwd()}")
    
    # Check if PDF exists
    pdf_file = "CASHAPP TRANSFER SAUCE 2025.pdf"
    if not Path(pdf_file).exists():
        print(f"Warning: {pdf_file} not found in toolkit directory")
        print("Please ensure your PDF file is in the toolkit directory")
    
    # Run setup if needed
    print("\nRunning setup...")
    try:
        subprocess.run([sys.executable, "setup.py"], check=True)
    except subprocess.CalledProcessError:
        print("Setup completed with warnings")
    
    # Launch the cracker
    print("\nLaunching PDF cracker...")
    try:
        subprocess.run([sys.executable, "advanced_pdf_cracker.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Cracker exited with error: {e}")
    except KeyboardInterrupt:
        print("\nCracker interrupted by user")

if __name__ == "__main__":
    main()
