from pathlib import Path
import argparse

def human_readable_size(size:int)->str:
   if size < 0:
      raise ValueError('size must be non-negative')
   for unit in ['B','KB','MB','GB','TB']:
      if size < 1024.0 or unit =='TB' :
         return f'{size:.2f}{unit}'
      size/=1024.0

def du(path=('.'),recursive=False):
    path = Path(path)

    if not path.exists():
       print('that path not exist:',path)
       return
    
    total_size = 0
    file_info = []

    try:
        if recursive:
           iterables = path.rglob('*')
        else:
           iterables = path.glob('*')

        for p in iterables:
            try:
               if p.is_file():
                  size = p.stat().st_size
                  total_size +=size
                  file_info.append((p,size))
            except OSError as e:
                print(f'read file error :{p},because{e}')

    except Exception as e :
       print(f'recursive path fail: {e}')
       return
    
    for p , s in file_info:
       hrs=human_readable_size(s)
       print('file: {p},size: {hrs}')

    total_hrs=human_readable_size(total_size)
    print(f'total size: {total_hrs}')



if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='like liunx du command')

    parser.add_argument('path',type=str,help='path to check')
    parser.add_argument('-r','--recursive',action='store_true',help='check path recursive')
    args = parser.parse_args()

    du(args.path,args.recursive)

