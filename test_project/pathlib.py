from pathlib import Path
from os import chdir

print('current directory:', Path.cwd())
print('home directory:', Path.home())

Path = Path('..')
print('current directory parent:', Path.cwd())

chdir('Path')
print('changed directory to Path:', Path.cwd())

chdir('..')

dir_path = Path('test_dir/sub_dir')
file_path = dir_path / 'test_file.txt'

dir_path.mkdir(parents=True, exist_ok=True)
Path('myfile.txt').touch()
Path('myfile.txt').write_text('Hello, World!')
Path('myfile.txt').rename('myfile_renamed.txt')


for py in Path('.').rglob('*.py'):
    print(py)



# count files suffixed with 
import collections
docs = path.home()

files=[path.suffix for path in docs.rglob('*') if path.is_file() and path.suffix]
file_counts: dict = collections.Counter(files)
for suffix, count in file_counts.items():
    print(f'{suffix}: {count}')


import prettytable
import datetime

path = Path('.')
pt = prettytable.PrettyTable(field_names=['File Name', 'Size (Bytes)', 'created', 'modified'])

pt.align['File Name'] = 'l '
pt.align['Size (Bytes)'] = 'r'
pt.align['created'] = 'l'       
pt.align['modified'] = 'l'
# left, right, center

for file in path.glob('*.py'):
    stats = file.stat()
    created = datetime.datetime.fromtimestamp(stats.st_ctime).strftime('%Y-%m-%d %H:%M:%S')
    modified = datetime.datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
    pt.add_row([file.name, stats.st_size, created, modified])


print(pt)