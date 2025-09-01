"""
RockYou Wordlist Optimizer for PDF Cracking
Filters and optimizes the RockYou wordlist for better performance
"""

import os
import re
from typing import List, Set

class RockYouOptimizer:
    def __init__(self):
        self.financial_keywords = {
            'cashapp', 'cash', 'app', 'transfer', 'money', 'bank', 'account',
            'payment', 'sauce', '2025', '2024', '2023', '2022', '2021', '2020',
            'hdfc', 'sbi', 'icici', 'axis', 'pnb', 'bob', 'canara',
            'statement', 'balance', 'transaction', 'deposit', 'withdrawal',
            'loan', 'credit', 'debit', 'invoice', 'receipt', 'salary',
            'payslip', 'itr', 'tax', 'contract', 'agreement'
        }
        
    def filter_by_length(self, wordlist_file: str, min_length: int = 4, max_length: int = 20) -> List[str]:
        """Filter passwords by length"""
        filtered = []
        with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                password = line.strip()
                if min_length <= len(password) <= max_length:
                    filtered.append(password)
        return filtered
    
    def filter_by_relevance(self, wordlist_file: str, output_file: str = "rockyou_filtered.txt") -> int:
        """Filter passwords that might be relevant to financial documents"""
        relevant_passwords = set()
        total_processed = 0
        
        print("Filtering RockYou wordlist for financial relevance...")
        
        with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as f:
            for line_num, line in enumerate(f, 1):
                password = line.strip().lower()
                total_processed += 1
                
                # Skip empty lines
                if not password:
                    continue
                
                # Check for financial keywords
                is_relevant = False
                for keyword in self.financial_keywords:
                    if keyword in password:
                        is_relevant = True
                        break
                
                # Check for common patterns
                if not is_relevant:
                    # Check for year patterns
                    if re.search(r'20\d{2}', password):
                        is_relevant = True
                    # Check for common financial patterns
                    elif re.search(r'(cash|bank|money|pay)', password):
                        is_relevant = True
                    # Check for number patterns (common in financial passwords)
                    elif re.search(r'\d{4,}', password):
                        is_relevant = True
                
                if is_relevant:
                    relevant_passwords.add(line.strip())  # Keep original case
                
                if line_num % 100000 == 0:
                    print(f"Processed {line_num:,} passwords, found {len(relevant_passwords):,} relevant")
        
        # Write filtered passwords
        with open(output_file, 'w', encoding='utf-8') as f:
            for password in sorted(relevant_passwords):
                f.write(password + '\n')
        
        print(f"Filtered {len(relevant_passwords):,} relevant passwords from {total_processed:,} total")
        print(f"Saved to: {output_file}")
        return len(relevant_passwords)
    
    def create_priority_wordlist(self, wordlist_file: str, output_file: str = "rockyou_priority.txt") -> int:
        """Create a priority wordlist with most likely passwords first"""
        priority_passwords = []
        regular_passwords = []
        
        print("Creating priority wordlist...")
        
        with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                password = line.strip()
                if not password:
                    continue
                
                password_lower = password.lower()
                
                # High priority: contains financial terms
                if any(keyword in password_lower for keyword in ['cashapp', 'cash', 'transfer', 'sauce', '2025']):
                    priority_passwords.append(password)
                # Medium priority: contains banking terms
                elif any(keyword in password_lower for keyword in ['bank', 'money', 'account', 'payment']):
                    priority_passwords.append(password)
                # Regular priority: everything else
                else:
                    regular_passwords.append(password)
        
        # Combine with priority first
        all_passwords = priority_passwords + regular_passwords
        
        # Write to file
        with open(output_file, 'w', encoding='utf-8') as f:
            for password in all_passwords:
                f.write(password + '\n')
        
        print(f"Created priority wordlist with {len(all_passwords):,} passwords")
        print(f"High priority: {len(priority_passwords):,}")
        print(f"Regular: {len(regular_passwords):,}")
        print(f"Saved to: {output_file}")
        return len(all_passwords)
    
    def optimize_for_pdf(self, rockyou_file: str):
        """Complete optimization process for PDF cracking"""
        if not os.path.exists(rockyou_file):
            print(f"Error: {rockyou_file} not found!")
            return
        
        print("=" * 60)
        print("ROCKYOU WORDLIST OPTIMIZER")
        print("=" * 60)
        
        # Get file size
        file_size = os.path.getsize(rockyou_file) / (1024 * 1024)  # MB
        print(f"Original file size: {file_size:.1f} MB")
        
        # Step 1: Filter by relevance
        print("\nStep 1: Filtering by relevance...")
        relevant_count = self.filter_by_relevance(rockyou_file, "rockyou_filtered.txt")
        
        # Step 2: Create priority wordlist
        print("\nStep 2: Creating priority wordlist...")
        priority_count = self.create_priority_wordlist("rockyou_filtered.txt", "rockyou_priority.txt")
        
        # Step 3: Create a smaller sample for quick testing
        print("\nStep 3: Creating sample wordlist...")
        sample_count = min(100000, priority_count)
        with open("rockyou_priority.txt", 'r', encoding='utf-8') as f:
            with open("rockyou_sample.txt", 'w', encoding='utf-8') as out_f:
                for i, line in enumerate(f):
                    if i >= sample_count:
                        break
                    out_f.write(line)
        
        print(f"\nOptimization complete!")
        print(f"Files created:")
        print(f"  - rockyou_filtered.txt ({relevant_count:,} passwords)")
        print(f"  - rockyou_priority.txt ({priority_count:,} passwords)")
        print(f"  - rockyou_sample.txt ({sample_count:,} passwords)")
        print(f"\nRecommended usage:")
        print(f"  1. Start with: python advanced_pdf_cracker.py (uses rockyou_sample.txt)")
        print(f"  2. If failed: python advanced_pdf_cracker.py (uses rockyou_priority.txt)")
        print(f"  3. For maximum coverage: Use full rockyou.txt")

def main():
    optimizer = RockYouOptimizer()
    
    # Common RockYou filenames
    possible_files = [
        "rockyou.txt",
        "rockyou-50.txt", 
        "rockyou-75.txt",
        "rockyou.txt.gz",
        "rockyou-50.txt.gz"
    ]
    
    rockyou_file = None
    for filename in possible_files:
        if os.path.exists(filename):
            rockyou_file = filename
            break
    
    if not rockyou_file:
        print("RockYou wordlist not found!")
        print("Please download and place one of these files in the current directory:")
        for filename in possible_files:
            print(f"  - {filename}")
        return
    
    print(f"Found RockYou wordlist: {rockyou_file}")
    optimizer.optimize_for_pdf(rockyou_file)

if __name__ == "__main__":
    main()
