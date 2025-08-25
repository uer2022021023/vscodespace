import shutil

src_file = "/root/test_project/test.py"
dst_file = "/root/test_project/test_copy.py"

# Copy the file
if os.path.exists(src_file):
    shutil.copy(src_file, dst_file)
    print(f"Copied {src_file} to {dst_file}")

# Big file
buffer_size = 1024 * 1024  # 1MB buffer size
if os.path.exists(src_file):
    with open(src_file, 'rb') as src, open(dst_file, 'wb') as dst:
        shutil.copyfileobj(src, dst, buffer_size)
    print(f"Copied {src_file} to {dst_file} using copyfileobj with buffer size {buffer_size}")


