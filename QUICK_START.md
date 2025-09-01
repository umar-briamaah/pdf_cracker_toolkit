
# Quick Usage Guide

## Basic Usage
```bash
cd pdf_cracker_toolkit
python advanced_pdf_cracker.py
```

## With RockYou Wordlist
```bash
# First, optimize the wordlist
python rockyou_optimizer.py

# Then run the cracker
python advanced_pdf_cracker.py
```

## Generate Password Variations
```bash
python password_mutator.py
python advanced_pdf_cracker.py  # Will use mutated wordlist
```

## GPU Acceleration (Advanced)
```bash
python hashcat_automate.py
```

## File Structure
- `CASHAPP TRANSFER SAUCE 2025.pdf` - Your target PDF
- `wordlist.txt` - Basic wordlist
- `rockyou.txt` - RockYou wordlist (if available)
- `advanced_pdf_cracker.py` - Main cracker (recommended)
- `pdf_brute_force.py` - Basic cracker
- `password_mutator.py` - Generate variations
- `rockyou_optimizer.py` - Optimize RockYou wordlist
- `hashcat_automate.py` - GPU acceleration
