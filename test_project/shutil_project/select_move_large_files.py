import shutil
from pathlib import Path

def move_large_files(src_dir, dest_dir, size_threshold_mb=100):
    src_dir = Path(src_dir)
    dest_dir = Path(dest_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)

    size_threshold = size_threshold_mb * 1024 * 1024  # Convert MB to bytes

    for file in src_dir.rglob('*'):
        if file.is_file() and file.stat().st_size > size_threshold:
            shutil.move(str(file), dest_dir / file.name)
            print(f"Moved {file} to {dest_dir / file.name}")


with open('test.dat','rb') as src, open('test_copy.dat','wb') as dst:
    shutil.copyfileobj(src,dst,1024*1024)  # 1MB buffer size