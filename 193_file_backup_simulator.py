"""
Project 193: Automated File Backup Archive Simulator
Concepts: datetime timestamping, file copy simulation, archive manifests.
"""
import datetime

FILES_TO_BACKUP = ["database.sqlite", "app_config.json", "user_data.csv"]

def run_backup():
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    archive_name = f"backup_{timestamp}.zip"
    print(f"Creating archive: {archive_name}")
    print("Compressing files:")
    for f in FILES_TO_BACKUP:
        print(f"  + Added: {f} (Compressed)")
    print(f"[OK] Backup complete! Archive saved as {archive_name}")

def main():
    print("=== AUTOMATED BACKUP UTILITY ===")
    run_backup()

if __name__ == "__main__":
    main()
