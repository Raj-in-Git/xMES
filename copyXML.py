import shutil
import csv
import os

def move_file(filepath):
    # Clean up the file path (remove BOM, spaces, and quotes)
    filepath = filepath.strip().replace('\ufeff', '').strip('"')

    # Build source and destination paths
    source = fr"\\10.168.155.18\alr\LogFiles\DirectDataLink_TMC8Machining\XML_Sorted\Line_10\2025\11\12\0050_1_1_2_1\partProcessed\ES -1\{filepath}"
    destination = fr"C:\Users\war4kor\Desktop\My Files\LP\12\{filepath}"

    # Ensure destination folder exists
    os.makedirs(os.path.dirname(destination), exist_ok=True)

    # Copy file if exists
    if os.path.exists(source):
        shutil.copy(source, destination)
        print(f"✅ Copied: {filepath}")
    else:
        print(f"⚠️ File not found: {source}")


def main():
    file_path = r"C:\Users\war4kor\Desktop\12.txt"

    # Read file list (use utf-8-sig to auto-handle BOM)
    with open(file_path, "r", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        for row in reader:
            if not row:
                continue  # skip empty lines
            filename = row[0]  # get the first column
            move_file(filename)


if __name__ == "__main__":
    main()
