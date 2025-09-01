"""
Password Mutation Script for Advanced PDF Cracking
Creates variations of base passwords for more comprehensive attacks
"""

import itertools
import string
from typing import List, Set

class PasswordMutator:
    def __init__(self):
        self.common_suffixes = ['123', '1234', '12345', '123456', '!', '@', '#', '$', '%']
        self.common_prefixes = ['', 'my', 'the', 'user', 'admin']
        self.year_suffixes = ['2020', '2021', '2022', '2023', '2024', '2025']
        self.month_suffixes = ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12']
        
    def generate_case_variations(self, word: str) -> Set[str]:
        """Generate all case variations of a word"""
        variations = set()
        word = word.strip()
        
        # Original word
        variations.add(word)
        
        # All lowercase
        variations.add(word.lower())
        
        # All uppercase
        variations.add(word.upper())
        
        # Capitalize first letter
        variations.add(word.capitalize())
        
        # Title case
        variations.add(word.title())
        
        # Alternating case
        alt_case = ''.join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(word))
        variations.add(alt_case)
        
        return variations
    
    def generate_numeric_variations(self, word: str) -> Set[str]:
        """Generate numeric variations of a word"""
        variations = set()
        word = word.strip()
        
        # Add common suffixes
        for suffix in self.common_suffixes:
            variations.add(word + suffix)
            variations.add(word + '_' + suffix)
            variations.add(word + '-' + suffix)
        
        # Add year suffixes
        for year in self.year_suffixes:
            variations.add(word + year)
            variations.add(word + '_' + year)
            variations.add(word + '-' + year)
        
        # Add month suffixes
        for month in self.month_suffixes:
            variations.add(word + month)
            variations.add(word + '_' + month)
            variations.add(word + '-' + month)
        
        return variations
    
    def generate_leet_speak(self, word: str) -> Set[str]:
        """Generate leet speak variations"""
        leet_map = {
            'a': ['a', '4', '@'],
            'e': ['e', '3'],
            'i': ['i', '1', '!'],
            'o': ['o', '0'],
            's': ['s', '5', '$'],
            't': ['t', '7'],
            'l': ['l', '1'],
            'g': ['g', '9'],
            'b': ['b', '8'],
            'z': ['z', '2']
        }
        
        variations = set()
        word = word.lower()
        
        # Generate all possible leet combinations
        def generate_leet_recursive(current_word, index):
            if index == len(word):
                variations.add(current_word)
                return
            
            char = word[index]
            if char in leet_map:
                for replacement in leet_map[char]:
                    generate_leet_recursive(current_word + replacement, index + 1)
            else:
                generate_leet_recursive(current_word + char, index + 1)
        
        generate_leet_recursive('', 0)
        return variations
    
    def generate_special_char_variations(self, word: str) -> Set[str]:
        """Generate variations with special characters"""
        variations = set()
        word = word.strip()
        
        special_chars = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '+', '=']
        
        # Add special characters at the end
        for char in special_chars:
            variations.add(word + char)
            variations.add(char + word)
        
        # Replace common characters with special characters
        replacements = {
            'a': '@',
            's': '$',
            'i': '!',
            'o': '0',
            'e': '3',
            'l': '1'
        }
        
        for old_char, new_char in replacements.items():
            if old_char in word.lower():
                variations.add(word.lower().replace(old_char, new_char))
                variations.add(word.upper().replace(old_char.upper(), new_char))
        
        return variations
    
    def generate_combined_variations(self, word: str) -> Set[str]:
        """Generate all possible combinations of variations"""
        all_variations = set()
        
        # Start with case variations
        case_vars = self.generate_case_variations(word)
        all_variations.update(case_vars)
        
        # Add numeric variations for each case variation
        for case_var in case_vars:
            all_variations.update(self.generate_numeric_variations(case_var))
            all_variations.update(self.generate_special_char_variations(case_var))
        
        # Add leet speak variations
        leet_vars = self.generate_leet_speak(word)
        all_variations.update(leet_vars)
        
        # Add numeric variations for leet speak
        for leet_var in leet_vars:
            all_variations.update(self.generate_numeric_variations(leet_var))
        
        return all_variations
    
    def process_wordlist(self, input_file: str, output_file: str, max_variations: int = 1000):
        """Process a wordlist and generate variations"""
        print(f"Processing wordlist: {input_file}")
        print(f"Output file: {output_file}")
        print(f"Max variations per word: {max_variations}")
        
        all_passwords = set()
        
        with open(input_file, 'r', encoding='utf-8', errors='ignore') as f:
            for line_num, line in enumerate(f, 1):
                word = line.strip()
                if not word or word.startswith('#'):
                    continue
                
                print(f"Processing word {line_num}: {word}")
                
                # Generate variations
                variations = self.generate_combined_variations(word)
                
                # Limit variations to prevent memory issues
                if len(variations) > max_variations:
                    variations = list(variations)[:max_variations]
                
                all_passwords.update(variations)
                
                if line_num % 100 == 0:
                    print(f"Processed {line_num} words, total passwords: {len(all_passwords)}")
        
        # Write to output file
        with open(output_file, 'w', encoding='utf-8') as f:
            for password in sorted(all_passwords):
                f.write(password + '\n')
        
        print(f"Generated {len(all_passwords)} password variations")
        print(f"Saved to: {output_file}")

def main():
    mutator = PasswordMutator()
    
    # Process the wordlist
    input_file = "wordlist.txt"
    output_file = "mutated_wordlist.txt"
    
    try:
        mutator.process_wordlist(input_file, output_file, max_variations=500)
        print("\nPassword mutation completed successfully!")
        print(f"Use '{output_file}' as your wordlist for PDF cracking.")
    except FileNotFoundError:
        print(f"Error: {input_file} not found. Please ensure the wordlist exists.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
