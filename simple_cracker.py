"""
Simple PDF Cracker - Single-threaded, reliable for Windows
"""

import PyPDF2
import os
from tqdm import tqdm

def try_password(pdf_path, password):
    """Test a single password against the PDF"""
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            if reader.decrypt(password) == 1:
                return True
    except Exception:
        pass
    return False

def save_unlocked_pdf(pdf_path, password, output_file="unlocked.pdf"):
    """Save the unlocked PDF"""
    try:
        reader = PyPDF2.PdfReader(open(pdf_path, 'rb'))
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

def main():
    pdf_file = "CASHAPP TRANSFER SAUCE 2025.pdf"
    
    # Try different wordlists in order of preference
    wordlists = [
        "rockyou_sample.txt",      # 100K sample
        "rockyou_priority.txt",    # 4.8M optimized
        "rockyou_filtered.txt",    # 4.8M filtered
        "rockyou.txt",             # 14M full
        "wordlist.txt"             # Basic wordlist
    ]
    
    print("=" * 60)
    print("SIMPLE PDF CRACKER")
    print("=" * 60)
    
    if not os.path.exists(pdf_file):
        print(f"Error: PDF file '{pdf_file}' not found.")
        return
    
    # Find the best available wordlist
    wordlist_file = None
    for wl in wordlists:
        if os.path.exists(wl):
            wordlist_file = wl
            break
    
    if not wordlist_file:
        print("Error: No wordlist found!")
        return
    
    # Count total passwords
    with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as f:
        total_passwords = sum(1 for _ in f)
    
    print(f"Using wordlist: {wordlist_file}")
    print(f"Total passwords: {total_passwords:,}")
    print(f"PDF file: {pdf_file}")
    print()
    
    # Start cracking
    with open(wordlist_file, 'r', encoding='utf-8', errors='ignore') as f:
        with tqdm(total=total_passwords, desc="Cracking passwords", unit="pw") as pbar:
            for line_num, line in enumerate(f, 1):
                password = line.strip()
                
                # Skip empty lines and comments
                if not password or password.startswith('#'):
                    pbar.update(1)
                    continue
                
                # Test password
                if try_password(pdf_file, password):
                    print(f"\n🎉 SUCCESS! Password found: '{password}'")
                    print(f"⏱️  Found at position: {line_num:,}")
                    print(f"🔓 Wordlist: {wordlist_file}")
                    
                    # Save unlocked PDF
                    save_unlocked_pdf(pdf_file, password)
                    return True
                
                pbar.update(1)
                
                # Show progress every 10,000 passwords
                if line_num % 10000 == 0:
                    pbar.set_postfix({"Current": password[:20] + "..." if len(password) > 20 else password})
    
    print(f"\n❌ No password found in {wordlist_file}")
    print("💡 The PDF may have a very strong password or use advanced encryption")
    print("💡 Try using Hashcat for GPU acceleration or a larger wordlist")
    
    return False

if __name__ == "__main__":
    main()
