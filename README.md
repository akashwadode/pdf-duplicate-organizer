# PDF Duplicate Organizer

A Python script that automatically detects duplicate PDF files based on timestamped filenames and moves all copies of each duplicate group into a separate folder. Keeps single-instance files in place, helping you keep your workspace clean and organised.

## 🧠 How It Works

The script scans a specified folder for PDF files whose names match a pattern like:


It extracts the **static part** (the part before the timestamp) and groups files by that static name.

- If only **one** file exists for a static name → it is left untouched.
- If **two or more** files exist for the same static name → **all of them** (the oldest and all newer copies) are moved into a `Duplicates` subfolder.

This way you can quickly isolate files that have multiple versions without losing any data.

## ✨ Features

- Automatically groups files by their base name
- Moves **all** files belonging to a duplicate group into a single `Duplicates` folder
- Leaves single files in the original folder
- Skips non-PDF files and files that don’t match the expected timestamp format
- Creates the `Duplicates` folder if it doesn’t exist
- Simple configuration via environment variables or direct editing

## 📋 Requirements

- Python 3.6 or higher
- No external libraries required (all modules used are part of the standard library)

## 🔧 Installation

1. Clone this repository or download the script directly.

```bash
git clone https://github.com/yourusername/pdf-duplicate-organizer.git
cd pdf-duplicate-organizer