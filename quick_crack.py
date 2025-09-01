"""
Quick PDF Cracker - Tries high-priority passwords first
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
    
    # High-priority passwords to try first
    priority_passwords = [
        # Direct matches
        "cashapp", "CashApp", "CASHAPP",
        "transfer", "Transfer", "TRANSFER", 
        "sauce", "Sauce", "SAUCE",
        "2025", "2024", "2023",
        
        # Combinations
        "cashapp2025", "CashApp2025", "CASHAPP2025",
        "transfer2025", "Transfer2025", "TRANSFER2025",
        "sauce2025", "Sauce2025", "SAUCE2025",
        "cashapp123", "CashApp123", "CASHAPP123",
        "transfer123", "Transfer123", "TRANSFER123",
        "sauce123", "Sauce123", "SAUCE123",
        
        # Common patterns
        "password", "Password", "PASSWORD",
        "123456", "123456789", "password123",
        "admin", "Admin", "ADMIN",
        "test", "Test", "TEST",
        "user", "User", "USER",
        
        # Financial terms
        "bank", "Bank", "BANK",
        "money", "Money", "MONEY",
        "account", "Account", "ACCOUNT",
        "payment", "Payment", "PAYMENT",
        
        # Simple combinations
        "cash", "Cash", "CASH",
        "app", "App", "APP",
        "cashapp!", "CashApp!", "CASHAPP!",
        "transfer!", "Transfer!", "TRANSFER!",
        "sauce!", "Sauce!", "SAUCE!",
    ]
    
    print("=" * 60)
    print("QUICK PDF CRACKER - HIGH PRIORITY PASSWORDS")
    print("=" * 60)
    
    if not os.path.exists(pdf_file):
        print(f"Error: PDF file '{pdf_file}' not found.")
        return
    
    print(f"Testing {len(priority_passwords)} high-priority passwords...")
    
    with tqdm(total=len(priority_passwords), desc="Testing passwords", unit="pw") as pbar:
        for password in priority_passwords:
            if try_password(pdf_file, password):
                print(f"\n🎉 SUCCESS! Password found: '{password}'")
                save_unlocked_pdf(pdf_file, password)
                return True
            pbar.update(1)
    
    print("\n❌ No password found in high-priority list.")
    print("💡 Try running the full RockYou wordlist cracker:")
    print("   python pdf_brute_force.py")
    
    return False

if __name__ == "__main__":
    main()
