import os
import shutil
from datetime import datetime


def backup_directory(project_dir, backup_dir="backups"):
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"backup_{timestamp}"

    os.makedirs(backup_dir, exist_ok=True)

    archive_path = shutil.make_archive(
        os.path.join(backup_dir, backup_name), 'zip', project_dir )
    print(f"Backup created at: {archive_path}")


if __name__ == "__main__":
    backup_directory("/root/test_project")