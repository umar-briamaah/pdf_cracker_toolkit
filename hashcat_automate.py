import subprocess
import os
import hashlib
import itertools
import string
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

PDF_FILE = "CASHAPP TRANSFER SAUCE 2025.pdf"
WORDLIST_FILE = "rockyou.txt"
HASH_FILE = "pdf.hash"
HASHCAT_PATH = "hashcat"  # Or full path, e.g., "/usr/bin/hashcat"

# Available wordlists in order of preference
WORDLISTS = [
    "wordlist.txt",
    "rockyou.txt", 
    "rockyou_filtered.txt",
    "rockyou_priority.txt"
]

# Common Hashcat paths on Windows
HASHCAT_PATHS = [
    "hashcat",
    "hashcat.exe",
    r"C:\Program Files\hashcat\hashcat.exe",
    r"C:\hashcat\hashcat.exe",
    r"C:\Users\{}\AppData\Local\hashcat\hashcat.exe".format(os.getenv('USERNAME', '')),
]

def find_hashcat():
    """Find Hashcat executable on the system"""
    for path in HASHCAT_PATHS:
        if os.path.exists(path) or subprocess.run(["where", path.split('\\')[-1]], 
                                                 capture_output=True).returncode == 0:
            return path
    return None

def extract_hash():
    """Extract PDF hash using pdf2john.pl"""
    try:
        subprocess.run(["pdf2john.pl", PDF_FILE], stdout=open(HASH_FILE, 'w'))
        print(f"Hash extracted to {HASH_FILE}")
        return True
    except FileNotFoundError:
        print("Error: pdf2john.pl not found. Please install John the Ripper.")
        return False
    except Exception as e:
        print(f"Error extracting hash: {e}")
        return False

def crack_pdf_python(password_list):
    """Crack PDF using Python PyPDF2 library"""
    try:
        import PyPDF2
        print("Attempting to crack PDF using Python...")
        
        with open(PDF_FILE, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            
            for i, password in enumerate(password_list):
                if i % 1000 == 0 and i > 0:
                    print(f"Tried {i} passwords...")
                
                try:
                    if reader.decrypt(password):
                        print(f"Password found: {password}")
                        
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
            
            print("Password not found in wordlist.")
            return None
            
    except ImportError:
        print("Error: PyPDF2 not installed. Install with: pip install PyPDF2")
        return None
    except Exception as e:
        print(f"Error cracking PDF: {e}")
        return None

def load_wordlist(filename):
    """Load wordlist from file"""
    try:
        with open(filename, 'r', encoding='utf-8', errors='ignore') as f:
            return [line.strip() for line in f if line.strip()]
    except Exception as e:
        print(f"Error loading wordlist: {e}")
        return []

def generate_common_passwords():
    """Generate common password patterns"""
    common = [
        # Common passwords
        "password", "123456", "123456789", "qwerty", "abc123", "password123",
        "admin", "letmein", "welcome", "monkey", "dragon", "master", "hello",
        "freedom", "whatever", "qazwsx", "trustno1", "654321", "jordan23",
        "harley", "password1", "1234567890", "superman", "qazwsx", "michael",
        "football", "shadow", "master", "jennifer", "joshua", "jordan", "hunter",
        "michelle", "daniel", "andrew", "charlie", "justin", "matthew", "anthony",
        "jessica", "david", "james", "sarah", "ashley", "amanda", "jennifer",
        "joshua", "michael", "christopher", "daniel", "matthew", "anthony",
        "mark", "donald", "steven", "paul", "andrew", "joshua", "kenneth",
        "kevin", "brian", "george", "timothy", "ronald", "jason", "edward",
        "jeffrey", "ryan", "jacob", "gary", "nicholas", "eric", "jonathan",
        "stephen", "larry", "justin", "scott", "brandon", "benjamin", "samuel",
        "gregory", "frank", "raymond", "alexander", "patrick", "jack", "dennis",
        "jerry", "tyler", "aaron", "jose", "henry", "douglas", "adam", "peter",
        "nathan", "zachary", "kyle", "walter", "harold", "carl", "jeremy",
        "arthur", "lawrence", "sean", "christian", "ethan", "austin", "joe",
        "albert", "jesse", "willie", "ralph", "mason", "roy", "eugene", "wayne",
        "louis", "philip", "bobby", "johnny", "billy", "noah", "alan", "howard",
        "eugene", "arthur", "juan", "roger", "fred", "steve", "ralph", "eugene",
        "wayne", "louis", "philip", "bobby", "johnny", "billy", "noah", "alan",
        
        # Common patterns
        "123", "1234", "12345", "123456", "1234567", "12345678", "123456789",
        "qwerty", "qwertyuiop", "asdf", "asdfgh", "asdfghjkl", "zxcv", "zxcvbn",
        "password", "password1", "password12", "password123", "pass", "pass123",
        "admin", "admin123", "administrator", "root", "toor", "guest", "user",
        "test", "testing", "demo", "sample", "example", "default", "changeme",
        "welcome", "welcome123", "hello", "hello123", "hi", "hi123", "hey",
        "login", "login123", "signin", "signin123", "access", "access123",
        
        # Years
        "2020", "2021", "2022", "2023", "2024", "2025", "1990", "1991", "1992",
        "1993", "1994", "1995", "1996", "1997", "1998", "1999", "2000", "2001",
        "2002", "2003", "2004", "2005", "2006", "2007", "2008", "2009", "2010",
        "2011", "2012", "2013", "2014", "2015", "2016", "2017", "2018", "2019",
        
        # Common words with numbers
        "password1", "password2", "password3", "password4", "password5",
        "admin1", "admin2", "admin3", "admin4", "admin5",
        "user1", "user2", "user3", "user4", "user5",
        "test1", "test2", "test3", "test4", "test5",
        "demo1", "demo2", "demo3", "demo4", "demo5",
        
        # Empty and simple
        "", " ", "a", "aa", "aaa", "aaaa", "aaaaa", "aaaaaa",
        "1", "11", "111", "1111", "11111", "111111",
        "0", "00", "000", "0000", "00000", "000000",
    ]
    
    return common

def find_best_wordlist():
    """Find the best available wordlist"""
    for wordlist in WORDLISTS:
        if os.path.exists(wordlist):
            return wordlist
    return None

def run_hashcat():
    """Run Hashcat to crack the PDF password, with Python fallback"""
    # First try to find Hashcat
    hashcat_path = find_hashcat()
    
    if hashcat_path:
        print(f"Found Hashcat at: {hashcat_path}")
        
        if not os.path.exists(HASH_FILE):
            print("Hash file not found. Extracting hash first...")
            if not extract_hash():
                print("Falling back to Python method...")
                return run_python_crack()
        
        cmd = [
            hashcat_path, "-m", "10500", "-a", "0", HASH_FILE, WORDLIST_FILE, "-O", "-w", "3"
        ]
        
        print("Running Hashcat...")
        print(f"Command: {' '.join(cmd)}")
        
        try:
            process = subprocess.run(cmd, capture_output=True, text=True)
            if "Cracked" in process.stdout:
                show_cmd = [hashcat_path, "--show", "-m", "10500", HASH_FILE]
                result = subprocess.run(show_cmd, capture_output=True, text=True)
                password = result.stdout.split(":")[-1].strip()
                print(f"Password found: {password}")
                
                # Save unlocked PDF
                try:
                    import PyPDF2
                    reader = PyPDF2.PdfReader(open(PDF_FILE, 'rb'))
                    reader.decrypt(password)
                    writer = PyPDF2.PdfWriter()
                    for page in reader.pages:
                        writer.add_page(page)
                    with open("unlocked.pdf", 'wb') as out_file:
                        writer.write(out_file)
                    print("Unlocked PDF saved as 'unlocked.pdf'.")
                except Exception as e:
                    print(f"Error saving unlocked PDF: {e}")
            else:
                print("No password found with Hashcat.")
        except Exception as e:
            print(f"Error running Hashcat: {e}")
            print("Falling back to Python method...")
            return run_python_crack()
    else:
        print("Hashcat not found. Using Python fallback method...")
        return run_python_crack()

def run_python_crack():
    """Run Python-based PDF cracking"""
    print("Loading wordlist...")
    
    # Try to find the best wordlist
    best_wordlist = find_best_wordlist()
    if best_wordlist:
        print(f"Using wordlist: {best_wordlist}")
        password_list = load_wordlist(best_wordlist)
    else:
        print("No wordlist files found. Using common passwords only.")
        password_list = []
    
    # Add common passwords at the beginning for faster cracking
    common_passwords = generate_common_passwords()
    password_list = common_passwords + password_list
    
    # Remove duplicates while preserving order
    seen = set()
    unique_passwords = []
    for pwd in password_list:
        if pwd not in seen:
            seen.add(pwd)
            unique_passwords.append(pwd)
    
    password_list = unique_passwords
    
    if not password_list:
        print("No passwords to try.")
        return
    
    print(f"Loaded {len(password_list)} unique passwords (including common patterns).")
    print("Starting Python-based PDF cracking...")
    
    start_time = time.time()
    result = crack_pdf_python(password_list)
    end_time = time.time()
    
    if result:
        print(f"Success! Password found in {end_time - start_time:.2f} seconds.")
    else:
        print(f"Password not found. Tried {len(password_list)} passwords in {end_time - start_time:.2f} seconds.")

if __name__ == "__main__":
    print("PDF Password Cracker using Hashcat")
    print("=" * 40)
    print(f"PDF File: {PDF_FILE}")
    
    # Find the best available wordlist
    best_wordlist = find_best_wordlist()
    if best_wordlist:
        print(f"Wordlist: {best_wordlist}")
    else:
        print("Wordlist: Using common passwords only")
    
    print(f"Hash File: {HASH_FILE}")
    print()
    
    if not os.path.exists(PDF_FILE):
        print(f"Error: PDF file '{PDF_FILE}' not found.")
        exit(1)
    
    # Check if at least one wordlist exists or we have common passwords
    if not best_wordlist:
        print("Warning: No wordlist files found. Will try common passwords only.")
    
    run_hashcat()
