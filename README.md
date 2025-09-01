# PDF Password Cracker Toolkit

A comprehensive toolkit for cracking PDF passwords using multiple methods including Hashcat integration and Python fallback options.

## Features

- **Hashcat Integration**: Automatic detection and usage of Hashcat for high-performance password cracking
- **Python Fallback**: Pure Python implementation when Hashcat is not available
- **Multiple Wordlists**: Support for various wordlist formats and automatic selection
- **Common Password Patterns**: Built-in common password patterns for faster cracking
- **Progress Reporting**: Real-time progress updates and timing information
- **Automatic PDF Unlocking**: Saves unlocked PDFs automatically when password is found

## Files

### Main Scripts
- `hashcat_automate.py` - Main script with Hashcat integration and Python fallback
- `quick_crack_rockyou.py` - Optimized script for rockyou.txt wordlist
- `simple_cracker.py` - Basic PDF password cracker
- `advanced_pdf_cracker.py` - Advanced cracking with multiple strategies
- `pdf_brute_force.py` - Brute force password generation

### Utility Scripts
- `password_mutator.py` - Password mutation and generation
- `rockyou_optimizer.py` - Wordlist optimization tools
- `launch_pdf_cracker.py` - Launcher script

### Batch Files
- `run_cracker.bat` - Windows batch file to run the cracker
- `run_cracker.ps1` - PowerShell script for Windows

## Installation

1. Clone the repository:
```bash
git clone https://github.com/umar-briamaah/pdf_cracker_toolkit.git
cd pdf_cracker_toolkit
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Install Hashcat for better performance:
   - Download from: https://hashcat.net/hashcat/
   - Add to system PATH or place in project directory

## Usage

### Basic Usage
```bash
python hashcat_automate.py
```

### Quick Rockyou Cracking
```bash
python quick_crack_rockyou.py
```

### Using Batch Files (Windows)
```bash
run_cracker.bat
# or
run_cracker.ps1
```

## Wordlists

The toolkit supports multiple wordlist formats:
- `wordlist.txt` - Custom wordlist (included)
- `rockyou.txt` - Popular password list (download separately)
- `rockyou_filtered.txt` - Filtered version
- `rockyou_priority.txt` - Prioritized common passwords

**Note**: Large wordlists like `rockyou.txt` are not included in the repository due to GitHub file size limits. Download them separately if needed.

## Configuration

Edit the configuration variables at the top of each script:
- `PDF_FILE` - Path to the PDF file to crack
- `WORDLIST_FILE` - Path to the wordlist file
- `HASH_FILE` - Path for hash extraction (if using Hashcat)

## Security Notice

This tool is for educational and legitimate password recovery purposes only. Only use it on PDFs you own or have explicit permission to access.

## Requirements

- Python 3.6+
- PyPDF2
- (Optional) Hashcat for better performance

## License

This project is for educational purposes. Use responsibly and in accordance with applicable laws.