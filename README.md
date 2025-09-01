# PDF Password Brute Force Cracker

This comprehensive toolkit provides multiple methods to crack password-protected PDF files using various attack techniques including brute force, dictionary attacks, hybrid attacks, and mask attacks.

## Quick Start

### Windows Users
1. **Double-click** `run_cracker.bat` or `run_cracker.ps1`
2. Follow the on-screen prompts
3. The script will automatically detect the best wordlist and run the appropriate cracker

### Manual Setup
1. **Install dependencies**: `pip install -r requirements.txt`
2. **Run setup**: `python setup.py`
3. **Start cracking**: `python advanced_pdf_cracker.py`

## Files Included

### Core Scripts
- `advanced_pdf_cracker.py` - **Main cracker** with multiple attack modes (RECOMMENDED)
- `pdf_brute_force.py` - Basic Python script using PyPDF2 with multiprocessing
- `password_mutator.py` - Password mutation script for generating variations
- `hashcat_automate.py` - Bonus script using Hashcat for GPU acceleration

### Wordlists
- `wordlist.txt` - Enhanced wordlist with financial/banking terms
- `rockyou.txt` - RockYou wordlist (download separately)
- `rockyou_optimizer.py` - Optimizes RockYou wordlist for your PDF

### Utilities
- `setup.py` - Setup script to organize files and check dependencies
- `run_cracker.bat` - Windows batch file for easy execution
- `run_cracker.ps1` - PowerShell script for easy execution
- `requirements.txt` - Python dependencies
- `QUICK_START.md` - Quick reference guide

## Method 1: Basic Python Script (Recommended for beginners)

### Prerequisites

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

### Usage

1. Place your PDF file and wordlist in the same directory as the script
2. Update the `PDF_FILE` variable in the script if your PDF has a different name
3. Run the script:
```bash
python pdf_brute_force.py
```

### Features

- **Multiprocessing**: Uses all CPU cores for faster cracking
- **Progress Bar**: Shows real-time progress with tqdm
- **Memory Efficient**: Processes wordlist in chunks to handle large files
- **Auto-save**: Automatically saves unlocked PDF as "unlocked.pdf"
- **Error Handling**: Robust error handling for corrupted files

### Performance

- On a decent 8-core CPU: 1,000-5,000 passwords per second
- For 10M wordlist: approximately 30-60 minutes
- Memory usage: Low (processes in chunks)

## Method 2: Advanced PDF Cracker (Recommended for power users)

### Features

- **Multiple Attack Modes**: Dictionary, Hybrid, Mask, and Brute Force attacks
- **Intelligent Attack Sequence**: Runs attacks in order of efficiency
- **Custom Mask Patterns**: Define custom password patterns
- **Hybrid Attacks**: Combines dictionary words with common suffixes
- **Progress Tracking**: Real-time progress for each attack method

### Usage

```bash
python advanced_pdf_cracker.py
```

### Attack Modes Explained

1. **Dictionary Attack**: Uses wordlist with common passwords
2. **Hybrid Attack**: Dictionary words + numeric/special character suffixes
3. **Mask Attack**: Custom patterns (e.g., "?l?l?d?d" = 2 letters + 2 digits)
4. **Brute Force**: Systematic character combination testing

### Mask Attack Examples

```bash
# 4-digit PIN
?d?d?d?d

# 3 letters + 3 digits
?l?l?l?d?d?d

# Mixed case + numbers
?u?l?l?d?d

# All characters
?a?a?a?a
```

Where:
- `?l` = lowercase letter
- `?u` = uppercase letter  
- `?d` = digit
- `?s` = special character
- `?a` = any character

## Method 3: Password Mutation (Enhance your wordlist)

### Features

- **Case Variations**: All possible case combinations
- **Numeric Suffixes**: Adds numbers, years, months
- **Leet Speak**: Character substitutions (a=4, e=3, etc.)
- **Special Characters**: Adds symbols and punctuation
- **Combined Variations**: All possible combinations

### Usage

```bash
python password_mutator.py
```

This will process your `wordlist.txt` and create `mutated_wordlist.txt` with thousands of variations.

### Example Output

Original word: `password`
Generated variations:
- `password123`
- `Password!`
- `P@ssw0rd`
- `password2025`
- `PASSWORD`
- And many more...

## Method 4: Hashcat Integration (Advanced users)

### Prerequisites

1. Install Hashcat and John the Ripper
2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

### Usage

```bash
python hashcat_automate.py
```

### Features

- **GPU Acceleration**: Much faster than CPU-only methods
- **Automatic Hash Extraction**: Uses pdf2john.pl to extract hashes
- **Auto-save**: Saves unlocked PDF after successful crack

### Performance

- GPU acceleration: millions of passwords per second
- Much faster than CPU-only methods

## Wordlist Tips

### Creating Large Wordlists

1. **Download popular wordlists**:
   - RockYou.txt (14M passwords)
   - SecLists wordlists
   - Custom dictionaries

2. **Split large files** (for files > 100GB):
```bash
split -l 10000000 wordlist.txt split_
```

3. **Add mutations** to common words:
   - Add numbers: "password123"
   - Case variations: "Password", "PASSWORD"
   - Common substitutions: "p@ssw0rd"

### Sample Wordlist

The included `wordlist.txt` contains common passwords and variations relevant to your PDF file.

## Configuration Options

### Python Script Settings

```python
PDF_FILE = "CASHAPP TRANSFER SAUCE 2025.pdf"  # Your PDF file
WORDLIST_FILE = "wordlist.txt"  # Your wordlist file
NUM_WORKERS = os.cpu_count() or 4  # CPU cores to use
CHUNK_SIZE = 10000  # Passwords per chunk
```

### Hashcat Settings

```python
HASHCAT_PATH = "hashcat"  # Path to hashcat executable
# Hash mode 10500 = PDF 1.4 - 1.6 (Acrobat 5-8)
# Hash mode 10700 = PDF 1.7 Level 3 (Acrobat 9)
# Hash mode 10800 = PDF 1.7 Level 8 (Acrobat 10-11)
```

## Troubleshooting

### Common Issues

1. **"PDF file not found"**: Check file path and name
2. **"Wordlist file not found"**: Ensure wordlist.txt exists
3. **"PyPDF2 not found"**: Run `pip install -r requirements.txt`
4. **"Hashcat not found"**: Install Hashcat and add to PATH

### Performance Optimization

1. **Increase workers**: Set `NUM_WORKERS` to your CPU core count
2. **Use SSD**: Store files on SSD for faster I/O
3. **Close other programs**: Free up system resources
4. **Use GPU**: Switch to Hashcat method for GPU acceleration

## Legal and Ethical Considerations

### ⚠️ IMPORTANT LEGAL NOTICE

**This toolkit is for educational purposes and legitimate password recovery only.**

### Legal Requirements

1. **Ownership**: Only use on PDF files you own or have explicit written permission to test
2. **Authorization**: Obtain proper authorization before testing on any system or document
3. **Compliance**: Ensure compliance with local laws and regulations regarding cybersecurity
4. **Responsibility**: Users are solely responsible for any misuse of these tools

### Ethical Guidelines

1. **Penetration Testing**: Use only in authorized penetration testing scenarios
2. **Data Protection**: Respect privacy and confidentiality of any data accessed
3. **Professional Use**: Follow ethical hacking principles and professional standards
4. **Disclosure**: Report any vulnerabilities found to the appropriate authorities

### Prohibited Uses

- ❌ Unauthorized access to others' documents
- ❌ Breaking into systems without permission
- ❌ Violating privacy or confidentiality
- ❌ Any illegal activities

### Recommended Use Cases

- ✅ Recovering forgotten passwords for your own documents
- ✅ Authorized penetration testing
- ✅ Educational and research purposes
- ✅ Security assessment with proper authorization

**The authors are not responsible for any misuse of these tools. Use at your own risk and ensure compliance with applicable laws.**

## Advanced Techniques and Tips

### Password Cracking Strategies

1. **Start with Dictionary Attacks**: Use the enhanced wordlist with financial terms
2. **Generate Variations**: Run `password_mutator.py` to create thousands of variations
3. **Use Hybrid Attacks**: Combine dictionary words with common suffixes
4. **Try Mask Attacks**: For known patterns (e.g., 4-digit PINs, date formats)
5. **Brute Force Last**: Use as a last resort due to time constraints

### Enhanced Wordlist Features

The included `wordlist.txt` contains:
- **Financial Terms**: bank, statement, account, transaction, etc.
- **Bank Names**: HDFC, SBI, ICICI, Axis, etc.
- **Document Types**: ITR, salary, payslip, contract, etc.
- **Date Variations**: All months and years (2020-2025)
- **Common Patterns**: Sequential numbers, repeated digits
- **Special Characters**: Common punctuation and symbols

### Performance Optimization

1. **Use Advanced Cracker**: `advanced_pdf_cracker.py` runs multiple attack modes automatically
2. **Generate Mutations**: Create `mutated_wordlist.txt` for better success rates
3. **GPU Acceleration**: Use Hashcat for maximum speed
4. **Targeted Attacks**: Focus on relevant terms for your specific PDF
5. **Parallel Processing**: Utilize all CPU cores for faster cracking

### Success Tips

1. **Start with the enhanced wordlist**: Contains targeted financial terms
2. **Run password mutations**: Generate thousands of variations automatically
3. **Use the advanced cracker**: Multiple attack modes in one tool
4. **Be patient**: Complex passwords may take hours or days
5. **Monitor progress**: Watch the progress bars for estimated completion time
6. **Try different approaches**: If one method fails, try another attack mode

### Workflow Recommendation

1. **First**: Run `python advanced_pdf_cracker.py` (uses enhanced wordlist)
2. **If failed**: Run `python password_mutator.py` to generate variations
3. **Then**: Run `python advanced_pdf_cracker.py` again (will use mutated wordlist)
4. **For maximum speed**: Use `python hashcat_automate.py` with GPU acceleration
