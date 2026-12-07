"""
Project 152: Duplicate File Detector (Hash-based)
Concepts: hashlib, SHA-256 chunked reading, dictionary grouping by hash.
"""
import hashlib
import os

def hash_content(text_data):
    return hashlib.sha256(text_data.encode("utf-8")).hexdigest()

def main():
    print("=== DUPLICATE FILE FINDER (SIMULATION) ===")
    # Simulated file dataset
    mock_files = {
        "report_final.docx": "Quarterly earnings report data with revenue summary.",
        "avatar_backup.png": "binary_image_data_sample_12345",
        "copy_of_report.docx": "Quarterly earnings report data with revenue summary.",
        "random_notes.txt": "Meeting notes regarding project roadmap.",
        "avatar_copy.png": "binary_image_data_sample_12345",
        "unique_doc.pdf": "Important legal contract terms and conditions."
    }

    hash_map = {}
    for filename, content in mock_files.items():
        h = hash_content(content)
        hash_map.setdefault(h, []).append(filename)

    print("Scanned simulated directory...")
    duplicates_found = False
    for h, files in hash_map.items():
        if len(files) > 1:
            duplicates_found = True
            print(f"\n⚠️ Duplicate Group (SHA-256: {h[:12]}...):")
            for f in files:
                print(f"   └── {f}")

    if not duplicates_found:
        print("No duplicate files found.")

if __name__ == "__main__":
    main()
