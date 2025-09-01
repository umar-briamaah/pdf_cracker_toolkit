"""
PDF Cracker Toolkit Setup Script
Helps set up the environment and organize files
"""

import os
import sys
import shutil
from pathlib import Path

class PDFCrackerSetup:
    def __init__(self):
        self.toolkit_dir = Path(__file__).parent
        self.project_root = self.toolkit_dir.parent
        
    def check_rockyou_wordlist(self):
        """Check for RockYou wordlist in the project root"""
        possible_files = [
            "rockyou.txt",
            "rockyou-50.txt", 
            "rockyou-75.txt",
            "rockyou.txt.gz",
            "rockyou-50.txt.gz"
        ]
        
        found_files = []
        for filename in possible_files:
            file_path = self.project_root / filename
            if file_path.exists():
                found_files.append(str(file_path))
        
        return found_files
    
    def move_rockyou_to_toolkit(self, rockyou_file):
        """Move RockYou wordlist to toolkit directory"""
        source = Path(rockyou_file)
        destination = self.toolkit_dir / source.name
        
        if source.exists():
            shutil.move(str(source), str(destination))
            print(f"Moved {source.name} to toolkit directory")
            return True
        return False
    
    def setup_environment(self):
        """Set up the complete environment"""
        print("=" * 60)
        print("PDF CRACKER TOOLKIT SETUP")
        print("=" * 60)
        
        # Check current directory structure
        print(f"Toolkit directory: {self.toolkit_dir}")
        print(f"Project root: {self.project_root}")
        
        # List current files
        print("\nCurrent toolkit files:")
        for file in self.toolkit_dir.iterdir():
            if file.is_file():
                size = file.stat().st_size / (1024 * 1024)  # MB
                print(f"  - {file.name} ({size:.1f} MB)")
        
        # Check for RockYou wordlist
        print("\nChecking for RockYou wordlist...")
        rockyou_files = self.check_rockyou_wordlist()
        
        if rockyou_files:
            print(f"Found RockYou wordlist(s): {rockyou_files}")
            
            # Move the first one to toolkit
            if len(rockyou_files) > 0:
                moved = self.move_rockyou_to_toolkit(rockyou_files[0])
                if moved:
                    print("RockYou wordlist moved to toolkit directory")
                    
                    # Run optimizer
                    print("\nRunning RockYou optimizer...")
                    os.chdir(self.toolkit_dir)
                    os.system("python rockyou_optimizer.py")
        else:
            print("No RockYou wordlist found in project root")
            print("Please download RockYou wordlist and place it in the project root")
            print("Then run this setup script again")
        
        # Check Python dependencies
        print("\nChecking Python dependencies...")
        try:
            import PyPDF2
            print("✓ PyPDF2 is installed")
        except ImportError:
            print("✗ PyPDF2 not found - run: pip install PyPDF2")
        
        try:
            import tqdm
            print("✓ tqdm is installed")
        except ImportError:
            print("✗ tqdm not found - run: pip install tqdm")
        
        # Create usage instructions
        self.create_usage_guide()
        
        print("\n" + "=" * 60)
        print("SETUP COMPLETE!")
        print("=" * 60)
        print("Next steps:")
        print("1. cd pdf_cracker_toolkit")
        print("2. python advanced_pdf_cracker.py")
        print("3. Or run: python pdf_brute_force.py")
    
    def create_usage_guide(self):
        """Create a quick usage guide"""
        guide_content = """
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
"""
        
        with open(self.toolkit_dir / "QUICK_START.md", 'w') as f:
            f.write(guide_content)
        
        print("Created QUICK_START.md guide")

def main():
    setup = PDFCrackerSetup()
    setup.setup_environment()

if __name__ == "__main__":
    main()
