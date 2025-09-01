"""
Advanced PDF Password Cracker with Multiple Attack Modes
Supports Brute Force, Dictionary, Hybrid, and Mask attacks
"""

import PyPDF2
import concurrent.futures
import os
import sys
import itertools
import string
import time
from tqdm import tqdm
from typing import List, Set, Optional

class AdvancedPDFCracker:
    def __init__(self, pdf_file: str):
        self.pdf_file = pdf_file
        self.found_password = None
        self.start_time = None
        
    def verify_pdf(self) -> bool:
        """Verify that the PDF file exists and is encrypted"""
        if not os.path.exists(self.pdf_file):
            print(f"Error: PDF file '{self.pdf_file}' not found.")
            return False
        
        try:
            with open(self.pdf_file, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                if not reader.is_encrypted:
                    print("Warning: PDF file is not encrypted.")
                    return False
                print(f"PDF file verified. Encryption detected.")
                return True
        except Exception as e:
            print(f"Error reading PDF file: {e}")
            return False
    
    def try_password(self, password: str) -> bool:
        """Test a single password against the PDF"""
        try:
            with open(self.pdf_file, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                if reader.decrypt(password) == 1:
                    return True
        except Exception:
            pass
        return False
    
    def brute_force_attack(self, max_length: int = 6, charset: str = None) -> Optional[str]:
        """Brute force attack with configurable parameters"""
        if charset is None:
            charset = string.ascii_lowercase + string.digits
        
        print(f"Starting brute force attack (max length: {max_length}, charset: {len(charset)} chars)")
        
        for length in range(1, max_length + 1):
            print(f"Trying passwords of length {length}...")
            total_combinations = len(charset) ** length
            
            with tqdm(total=total_combinations, desc=f"Length {length}", unit="pw") as pbar:
                for password_tuple in itertools.product(charset, repeat=length):
                    password = ''.join(password_tuple)
                    pbar.update(1)
                    
                    if self.try_password(password):
                        return password
                    
                    # Check if we should stop
                    if self.found_password:
                        return self.found_password
        
        return None
    
    def dictionary_attack(self, wordlist_file: str, use_multiprocessing: bool = True) -> Optional[str]:
        """Dictionary attack with optional multiprocessing"""
        if not os.path.exists(wordlist_file):
            print(f"Error: Wordlist file '{wordlist_file}' not found.")
            return None
        
        print(f"Starting dictionary attack with {wordlist_file}")
        
        # Count total lines
        with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as f:
            total_lines = sum(1 for _ in f)
        
        print(f"Wordlist size: {total_lines} entries")
        
        if use_multiprocessing and total_lines > 1000:
            return self._dictionary_attack_parallel(wordlist_file, total_lines)
        else:
            return self._dictionary_attack_sequential(wordlist_file, total_lines)
    
    def _dictionary_attack_sequential(self, wordlist_file: str, total_lines: int) -> Optional[str]:
        """Sequential dictionary attack"""
        with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as f:
            with tqdm(total=total_lines, desc="Dictionary attack", unit="pw") as pbar:
                for line in f:
                    password = line.strip()
                    if not password or password.startswith('#'):
                        pbar.update(1)
                        continue
                    
                    if self.try_password(password):
                        return password
                    
                    pbar.update(1)
        
        return None
    
    def _dictionary_attack_parallel(self, wordlist_file: str, total_lines: int) -> Optional[str]:
        """Parallel dictionary attack using multiprocessing"""
        num_workers = os.cpu_count() or 4
        chunk_size = 1000
        
        def process_chunk(chunk):
            for password in chunk:
                if self.try_password(password.strip()):
                    return password
            return None
        
        with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as f:
            with concurrent.futures.ProcessPoolExecutor(max_workers=num_workers) as executor:
                futures = []
                chunk = []
                
                with tqdm(total=total_lines, desc="Dictionary attack", unit="pw") as pbar:
                    for line in f:
                        password = line.strip()
                        if not password or password.startswith('#'):
                            pbar.update(1)
                            continue
                        
                        chunk.append(password)
                        if len(chunk) >= chunk_size:
                            futures.append(executor.submit(process_chunk, chunk))
                            chunk = []
                            pbar.update(chunk_size)
                    
                    if chunk:
                        futures.append(executor.submit(process_chunk, chunk))
                        pbar.update(len(chunk))
                
                # Check results
                for future in concurrent.futures.as_completed(futures):
                    result = future.result()
                    if result:
                        # Cancel remaining tasks
                        for f in futures:
                            f.cancel()
                        return result
        
        return None
    
    def hybrid_attack(self, wordlist_file: str, max_suffix_length: int = 4) -> Optional[str]:
        """Hybrid attack: dictionary words + common suffixes"""
        if not os.path.exists(wordlist_file):
            print(f"Error: Wordlist file '{wordlist_file}' not found.")
            return None
        
        print(f"Starting hybrid attack (max suffix length: {max_suffix_length})")
        
        # Common suffixes to try
        suffixes = []
        for length in range(1, max_suffix_length + 1):
            suffixes.extend([''.join(p) for p in itertools.product(string.digits, repeat=length)])
            suffixes.extend([''.join(p) for p in itertools.product(string.ascii_lowercase, repeat=length)])
        
        # Add special characters
        suffixes.extend(['!', '@', '#', '$', '%', '^', '&', '*'])
        
        with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as f:
            words = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        
        total_attempts = len(words) * len(suffixes)
        print(f"Total hybrid attempts: {total_attempts}")
        
        with tqdm(total=total_attempts, desc="Hybrid attack", unit="pw") as pbar:
            for word in words:
                for suffix in suffixes:
                    password = word + suffix
                    if self.try_password(password):
                        return password
                    pbar.update(1)
        
        return None
    
    def mask_attack(self, mask: str) -> Optional[str]:
        """Mask attack with custom pattern"""
        print(f"Starting mask attack with pattern: {mask}")
        
        # Parse mask (e.g., "?l?l?d?d" = 2 letters + 2 digits)
        mask_chars = []
        i = 0
        while i < len(mask):
            if mask[i] == '?' and i + 1 < len(mask):
                char_type = mask[i + 1]
                if char_type == 'l':  # lowercase
                    mask_chars.append(string.ascii_lowercase)
                elif char_type == 'u':  # uppercase
                    mask_chars.append(string.ascii_uppercase)
                elif char_type == 'd':  # digits
                    mask_chars.append(string.digits)
                elif char_type == 's':  # special chars
                    mask_chars.append('!@#$%^&*()_+-=[]{}|;:,.<>?')
                elif char_type == 'a':  # all chars
                    mask_chars.append(string.ascii_letters + string.digits + '!@#$%^&*()_+-=[]{}|;:,.<>?')
                else:
                    mask_chars.append([mask[i + 1]])  # literal character
                i += 2
            else:
                mask_chars.append([mask[i]])  # literal character
                i += 1
        
        total_combinations = 1
        for charset in mask_chars:
            total_combinations *= len(charset)
        
        print(f"Total mask combinations: {total_combinations}")
        
        with tqdm(total=total_combinations, desc="Mask attack", unit="pw") as pbar:
            for password_tuple in itertools.product(*mask_chars):
                password = ''.join(password_tuple)
                if self.try_password(password):
                    return password
                pbar.update(1)
        
        return None
    
    def save_unlocked_pdf(self, password: str, output_file: str = "unlocked.pdf"):
        """Save the unlocked PDF"""
        try:
            reader = PyPDF2.PdfReader(open(self.pdf_file, 'rb'))
            reader.decrypt(password)
            writer = PyPDF2.PdfWriter()
            
            for page in reader.pages:
                writer.add_page(page)
            
            with open(output_file, 'wb') as out_file:
                writer.write(out_file)
            
            print(f"Unlocked PDF saved as '{output_file}'")
            return True
        except Exception as e:
            print(f"Error saving unlocked PDF: {e}")
            return False
    
    def run_attack_sequence(self, wordlist_file: str = "wordlist.txt"):
        """Run a sequence of attacks in order of efficiency"""
        print("=" * 60)
        print("ADVANCED PDF PASSWORD CRACKER")
        print("=" * 60)
        
        if not self.verify_pdf():
            return False
        
        self.start_time = time.time()
        
        # Attack sequence (ordered by efficiency)
        attacks = [
            ("Dictionary Attack", lambda: self.dictionary_attack(wordlist_file)),
            ("Hybrid Attack", lambda: self.hybrid_attack(wordlist_file)),
            ("Mask Attack (4 digits)", lambda: self.mask_attack("?d?d?d?d")),
            ("Mask Attack (3 letters + 3 digits)", lambda: self.mask_attack("?l?l?l?d?d?d")),
            ("Brute Force (4 chars)", lambda: self.brute_force_attack(max_length=4)),
        ]
        
        for attack_name, attack_func in attacks:
            print(f"\n--- {attack_name} ---")
            try:
                password = attack_func()
                if password:
                    elapsed_time = time.time() - self.start_time
                    print(f"\n🎉 SUCCESS! Password found: '{password}'")
                    print(f"⏱️  Time taken: {elapsed_time:.2f} seconds")
                    print(f"🔓 Attack method: {attack_name}")
                    
                    # Save unlocked PDF
                    self.save_unlocked_pdf(password)
                    return True
            except KeyboardInterrupt:
                print(f"\n⚠️  Attack interrupted by user")
                return False
            except Exception as e:
                print(f"❌ Error in {attack_name}: {e}")
                continue
        
        elapsed_time = time.time() - self.start_time
        print(f"\n❌ No password found after {elapsed_time:.2f} seconds")
        print("💡 Try:")
        print("   - Using a larger wordlist")
        print("   - Running password_mutator.py to generate variations")
        print("   - Using Hashcat for GPU acceleration")
        
        return False

def main():
    pdf_file = "CASHAPP TRANSFER SAUCE 2025.pdf"
    
    # Auto-detect best wordlist to use
    wordlist_priority = [
        "rockyou_sample.txt",      # Small sample for quick testing
        "rockyou_priority.txt",    # Optimized RockYou wordlist
        "rockyou_filtered.txt",    # Filtered RockYou wordlist
        "rockyou.txt",             # Full RockYou wordlist
        "mutated_wordlist.txt",    # Generated variations
        "wordlist.txt"             # Original wordlist
    ]
    
    wordlist_file = None
    for wordlist in wordlist_priority:
        if os.path.exists(wordlist):
            wordlist_file = wordlist
            break
    
    if not wordlist_file:
        print("No wordlist found! Please ensure at least 'wordlist.txt' exists.")
        return
    
    print(f"Using wordlist: {wordlist_file}")
    
    # Show wordlist info
    if os.path.exists(wordlist_file):
        with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as f:
            line_count = sum(1 for _ in f)
        print(f"Wordlist contains {line_count:,} passwords")
    
    cracker = AdvancedPDFCracker(pdf_file)
    cracker.run_attack_sequence(wordlist_file)

if __name__ == "__main__":
    main()
