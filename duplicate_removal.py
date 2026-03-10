import os
import re
import shutil
from collections import defaultdict

# === CONFIGURATION ===
WORK_FOLDER = r"C:\Users\ashh\Desktop\Work Files\Lab Report Pdf\03\1_3_26"

DUPLICATES_FOLDER = os.path.join(WORK_FOLDER, "Duplicates")  # will be created

# Regex to extract static name from filename
# Matches: "StaticPart_DD_MM_YYYY_HH_MM_SS_AM.pdf" or "StaticPart_DD_MM_YYYY_HH_MM_SS_PM.pdf"
PATTERN = re.compile(r'^(.*?)_\d{2}_\d{2}_\d{4}_\d{2}_\d{2}_\d{2}_(AM|PM)\.pdf$')

def extract_static_name(filename):
    match = PATTERN.match(filename)
    if match:
        return match.group(1)  # e.g., "Ku_Esta"
    return None

def main():
    # Create duplicates folder if it doesn't exist
    if not os.path.exists(DUPLICATES_FOLDER):
        os.makedirs(DUPLICATES_FOLDER)

    # Dictionary to group files by static name
    groups = defaultdict(list)

    # Iterate over files in Work folder
    for file in os.listdir(WORK_FOLDER):
        if not file.lower().endswith('.pdf'):
            continue
        static = extract_static_name(file)
        if static:
            groups[static].append(file)
        else:
            print(f"⚠️  Skipping file with unexpected name: {file}")

    # Process each group
    for static, files in groups.items():
        if len(files) == 1:
            print(f"✅ {static}: only one copy – keeping")
        else:
            print(f"\n🔁 {static}: {len(files)} copies found")
            # Sort files by date (if possible by filename, otherwise by modified time)
            # Since filenames contain timestamps, we can sort lexicographically to get oldest first
            files_sorted = sorted(files)
            # Keep the first (oldest) one, move the rest to duplicates folder
            keep = files_sorted[0]
            to_move = files_sorted[1:]
            print(f"   Keeping: {keep}")
            for dup in to_move:
                src = os.path.join(WORK_FOLDER, dup)
                dst = os.path.join(DUPLICATES_FOLDER, dup)
                shutil.move(src, dst)
                print(f"   Moved duplicate: {dup} → {DUPLICATES_FOLDER}")

    print("\n✅ Done. Check the 'Duplicates' folder for moved files.")

if __name__ == "__main__":
    main()