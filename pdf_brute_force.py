import PyPDF2
import concurrent.futures
import os
import sys
from tqdm import tqdm  # For progress bar

# Configuration
PDF_FILE = "CASHAPP TRANSFER SAUCE 2025.pdf"  # Your PDF file
WORDLIST_FILE = "rockyou_sample.txt"  # Use RockYou sample wordlist
NUM_WORKERS = os.cpu_count() or 4  # Use all CPU cores, default to 4 if undetected
CHUNK_SIZE = 10000  # Process wordlist in chunks to manage memory

def try_password(pdf_path, password):
    """Attempt to decrypt the PDF with a given password."""
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            if reader.is_encrypted:
                if reader.decrypt(password) == 1:  # 1 means success for user/owner password
                    return password
        return None
    except Exception:
        return None  # Ignore errors like invalid passwords

def brute_force_chunk(pdf_path, chunk):
    """Process a chunk of passwords."""
    for password in chunk:
        result = try_password(pdf_path, password.strip())
        if result:
            return result
    return None

def main():
    if not os.path.exists(PDF_FILE):
        print(f"Error: PDF file '{PDF_FILE}' not found.")
        sys.exit(1)
    
    if not os.path.exists(WORDLIST_FILE):
        print(f"Error: Wordlist file '{WORDLIST_FILE}' not found.")
        sys.exit(1)
    
    # Get total lines for progress (optional, can be slow for huge files)
    print("Counting wordlist entries...")
    total_lines = sum(1 for _ in open(WORDLIST_FILE, 'r'))
    print(f"Wordlist size: {total_lines} entries.")
    
    found_password = None
    with open(WORDLIST_FILE, 'r') as wl_file, concurrent.futures.ProcessPoolExecutor(max_workers=NUM_WORKERS) as executor:
        futures = []
        chunk = []
        
        # Read and submit chunks with progress
        with tqdm(total=total_lines, desc="Brute-forcing passwords", unit="pw") as pbar:
            for line in wl_file:
                chunk.append(line)
                if len(chunk) >= CHUNK_SIZE:
                    futures.append(executor.submit(brute_force_chunk, PDF_FILE, chunk))
                    chunk = []
                    pbar.update(CHUNK_SIZE)
            
            # Submit any remaining chunk
            if chunk:
                futures.append(executor.submit(brute_force_chunk, PDF_FILE, chunk))
                pbar.update(len(chunk))
        
        # Check results from futures
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            if result:
                found_password = result
                print(f"\nSuccess! Password found: '{found_password}'")
                # Cancel remaining tasks
                for f in futures:
                    f.cancel()
                break
    
    if not found_password:
        print("\nNo password found in the wordlist.")
    else:
        # Save unlocked PDF
        try:
            reader = PyPDF2.PdfReader(open(PDF_FILE, 'rb'))
            reader.decrypt(found_password)
            writer = PyPDF2.PdfWriter()
            for page in reader.pages:
                writer.add_page(page)
            with open("unlocked.pdf", 'wb') as out_file:
                writer.write(out_file)
            print("Unlocked PDF saved as 'unlocked.pdf'.")
        except Exception as e:
            print(f"Error saving unlocked PDF: {e}")

if __name__ == "__main__":
    main()
