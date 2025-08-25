from pathlib import Path
from os import chdir

print('current directory:', Path.cwd())
print('home directory:', Path.home())

Path = Path('..')
print('current directory parent:', Path.cwd())

chdir('Path')
print('changed directory to Path:', Path.cwd())

chdir('..')

