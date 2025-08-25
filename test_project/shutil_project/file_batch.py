import os
import shutil
from pathlib import Path    

def batch_copy(scr_dir, dst_dir,pattern='*'):
    scr_dir = Path(scr_dir)
    dst_dir = Path(dst_dir)
    dst_dir.mkdir(exist_ok=True)
# glob() is currently path  rglob is recursive
    for file in scr_dir.glob(pattern):
        shutil.copy(file, dst_dir / file.name)
        print(f"Copied {file} to {dst_dir / file.name}")

def batch_move(scr_dir, dst_dir,pattern='*'):
    scr_dir = Path(scr_dir)
    dst_dir = Path(dst_dir)
    dst_dir.mkdir(exist_ok=True)

    for file in scr_dir.glob(pattern):
        shutil.move(file, dst_dir / file.name)
        print(f"Moved {file} to {dst_dir / file.name}")

def batch_delete(scr_dir,pattern='*'):
    scr_dir = Path(scr_dir)

    for file in scr_dir.glob(pattern):
        if file.is_file():
            file.unlink()
            print(f"Deleted {file}")
        elif file.is_dir():
            shutil.rmtree(file)
            print(f"Deleted directory {file}")

if __name__ == "__main__":
    # Example usage
    src_directory = "/root/test_project"
    dst_directory = "/root/test_project_copy"

    # Batch copy all .py files
    batch_copy(src_directory, dst_directory, pattern='*.py')

    # Batch move all .txt files
    batch_move(src_directory, dst_directory, pattern='*.txt')

    # Batch delete all .log files in the source directory
    batch_delete(src_directory, pattern='*.log')