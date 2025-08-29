from pathlib import Path
def humam_readable_size(size:int)->str:
   if size < 0:
      raise ValueError('size must be non-negative')
   for unit in ['B','KB','MB','GB','TB']:
      if size < 1024.0 or unit =='TB' :
         return f'{size:.2f}{unit}'
      size/=1024.0

def get_size(path=('.'),recursive=False):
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
                  file_info.append(p,size)
            except OSError as e:
                print(f'read file error :{p},because{e}')

    except Exception as e :
       print(f'recursive path fail: {e}')
       return
    
    for p , s in file_info:
       hrs=humam_readable_size(s)
       print('file: {f},size: {hrs}')




if __name__ == '__main__':
    input_path = input("Enter the directory path: ")
    get_size(input_path,recursive=False)
