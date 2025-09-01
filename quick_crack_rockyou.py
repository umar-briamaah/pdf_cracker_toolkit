#!/usr/bin/env python3
"""
Quick PDF cracker using rockyou.txt wordlist
This script tries the most common passwords first, then uses rockyou.txt
"""

import os
import time
import PyPDF2

PDF_FILE = "CASHAPP TRANSFER SAUCE 2025.pdf"
ROCKYOU_FILE = "rockyou.txt"

def try_common_passwords():
    """Try the most common passwords first"""
    common = [
        "", " ", "password", "123456", "123456789", "qwerty", "abc123", 
        "password123", "admin", "letmein", "welcome", "monkey", "dragon", 
        "master", "hello", "freedom", "whatever", "qazwsx", "trustno1", 
        "654321", "jordan23", "harley", "password1", "1234567890", "superman",
        "michael", "football", "shadow", "jennifer", "joshua", "jordan", 
        "hunter", "michelle", "daniel", "andrew", "charlie", "justin", 
        "matthew", "anthony", "jessica", "david", "james", "sarah", "ashley",
        "amanda", "test", "testing", "demo", "sample", "example", "default",
        "changeme", "login", "signin", "access", "user", "guest", "root",
        "toor", "administrator", "admin123", "pass", "pass123", "hi", "hey",
        "2020", "2021", "2022", "2023", "2024", "2025", "1990", "2000",
        "password1", "password2", "admin1", "admin2", "user1", "user2",
        "test1", "test2", "demo1", "demo2", "123", "1234", "12345", "123456",
        "1234567", "12345678", "123456789", "qwerty", "asdf", "zxcv",
        "1", "11", "111", "1111", "11111", "111111", "0", "00", "000",
        "0000", "00000", "000000", "a", "aa", "aaa", "aaaa", "aaaaa", "aaaaaa"
    ]
    
    print("Trying common passwords first...")
    return try_passwords(common, "common passwords")

def try_rockyou_passwords():
    """Try passwords from rockyou.txt"""
    if not os.path.exists(ROCKYOU_FILE):
        print(f"Error: {ROCKYOU_FILE} not found.")
        return None
    
    print(f"Loading passwords from {ROCKYOU_FILE}...")
    passwords = []
    
    try:
        with open(ROCKYOU_FILE, 'r', encoding='utf-8', errors='ignore') as f:
            for i, line in enumerate(f):
                if i >= 100000:  # Limit to first 100k passwords for speed
                    break
                password = line.strip()
                if password:
                    passwords.append(password)
    except Exception as e:
        print(f"Error reading {ROCKYOU_FILE}: {e}")
        return None
    
    print(f"Loaded {len(passwords)} passwords from rockyou.txt")
    return try_passwords(passwords, "rockyou.txt")

def try_passwords(password_list, source_name):
    """Try a list of passwords against the PDF"""
    try:
        with open(PDF_FILE, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            
            print(f"Trying {len(password_list)} passwords from {source_name}...")
            start_time = time.time()
            
            for i, password in enumerate(password_list):
                if i % 1000 == 0 and i > 0:
                    elapsed = time.time() - start_time
                    print(f"Tried {i} passwords in {elapsed:.1f}s ({i/elapsed:.1f} pwd/s)")
                
                try:
                    if reader.decrypt(password):
                        elapsed = time.time() - start_time
                        print(f"\nSUCCESS! Password found: '{password}'")
                        print(f"Found in {elapsed:.2f} seconds after trying {i+1} passwords")
                        
                        # Save unlocked PDF
                        writer = PyPDF2.PdfWriter()
                        for page in reader.pages:
                            writer.add_page(page)
                        
                        with open("unlocked.pdf", 'wb') as out_file:
                            writer.write(out_file)
                        print("Unlocked PDF saved as 'unlocked.pdf'.")
                        return password
                except Exception:
                    continue
            
            elapsed = time.time() - start_time
            print(f"No password found in {source_name}. Tried {len(password_list)} passwords in {elapsed:.2f}s")
            return None
            
    except Exception as e:
        print(f"Error: {e}")
        return None

def main():
    print("Quick PDF Password Cracker")
    print("=" * 30)
    print(f"PDF File: {PDF_FILE}")
    print()
    
    if not os.path.exists(PDF_FILE):
        print(f"Error: PDF file '{PDF_FILE}' not found.")
        return
    
    # Try common passwords first
    result = try_common_passwords()
    if result:
        return
    
    print("\n" + "="*50)
    
    # Try rockyou.txt if common passwords didn't work
    result = try_rockyou_passwords()
    if result:
        return
    
    print("\nPassword not found. You may need a more comprehensive wordlist or different approach.")

if __name__ == "__main__":
    main()
