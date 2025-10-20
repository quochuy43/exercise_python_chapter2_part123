import zipfile
import os

def compress_file(file_path, zip_path):
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        zipf.write(file_path, os.path.basename(file_path))
    print(f"File compressed to {zip_path}")

def extract_file(zip_path, extract_path):
    with zipfile.ZipFile(zip_path, 'r') as zipf:
        zipf.extractall(extract_path)
    print(f"File extracted to {extract_path}")

# Example usage
file_to_compress = input("Enter file path to compress: ")
zip_file = input("Enter zip file path to create: ")
compress_file(file_to_compress, zip_file)

extract_to = input("Enter directory to extract to: ")
extract_file(zip_file, extract_to)