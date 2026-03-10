import os
import re
import shutil
from collections import defaultdict

# === CONFIGURATION ===
WORK_FOLDER = r"C:\Users\ashh\Desktop\Work Files\Lab Report Pdf\03\1_3_26"
DUPLICATES_FOLDER = os.path.join(WORK_FOLDER, "Duplicates")  # will be created if missing

# Regex to extract static name from filename
PATTERN = re.compile(r'^(.*?)_\d{2}_\d{2}_\d{4}_\d{2}_\d{2}_\d{2}_(AM|PM)\.pdf$')

def extract_static_name(filename):
    match = PATTERN.match(filename)
    if match:
        return match.group(1)
    return None

def main():
    # Create Duplicates folder if it doesn't exist
    if not os.path.exists(DUPLICATES_FOLDER):
        os.makedirs(DUPLICATES_FOLDER)
        print(f"📁 Created folder: {DUPLICATES_FOLDER}")

    # Group files by static name
    groups = defaultdict(list)

    for file in os.listdir(WORK_FOLDER):
        file_path = os.path.join(WORK_FOLDER, file)
        if not os.path.isfile(file_path):
            continue
        if not file.lower().endswith('.pdf'):
            continue

        static = extract_static_name(file)
        if static:
            groups[static].append(file)
        else:
            print(f"⚠️  Skipping file with unexpected name: {file}")

    # Process groups
    for static, files in groups.items():
        if len(files) == 1:
            print(f"✅ {static}: only one copy – keeping in main folder")
        else:
            print(f"\n🔁 {static}: {len(files)} copies found – moving ALL to Duplicates")
            for file in files:
                src = os.path.join(WORK_FOLDER, file)
                dst = os.path.join(DUPLICATES_FOLDER, file)
                # If a file with the same name already exists in Duplicates (unlikely), 
                # you could add a number suffix, but here we simply move.
                shutil.move(src, dst)
                print(f"   Moved: {file} → {DUPLICATES_FOLDER}")

    print("\n✅ Done. Only groups with multiple files have been moved to 'Duplicates'.")
    print("Single files remain in the main folder. Unmatched files are left untouched.")

if __name__ == "__main__":
    main()