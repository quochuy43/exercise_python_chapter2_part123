import zipfile
import os

def compress_file(file_path, zip_path):
    try:
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            zipf.write(file_path, os.path.basename(file_path))
        print(f"File đã được nén thành công vào {zip_path}")
    except Exception as e:
        print(f"Lỗi khi nén file: {str(e)}")

def decompress_file(zip_path, extract_path):
    try:
        with zipfile.ZipFile(zip_path, 'r') as zipf:
            zipf.extractall(extract_path)
        print(f"File đã được giải nén thành công vào {extract_path}")
    except Exception as e:
        print(f"Lỗi khi giải nén file: {str(e)}")

# Ví dụ sử dụng
if __name__ == "__main__":
    # Nén file
    compress_file('example.txt', 'example.zip')
    # Giải nén file
    decompress_file('example.zip', 'extracted_files')