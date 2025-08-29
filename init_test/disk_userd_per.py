import psutil
import argparse
import datetime
from pathlib import Path
def human_readable_size(size:int)->str:
   if size < 0:
      raise ValueError('size must be non-negative')
   for unit in ['B','KB','MB','GB','TB']:
      if size < 1024.0 or unit =='TB' :
         return f'{size:.2f}{unit}'
      size/=1024.0

def disk_usage(path='/'):
    usage = psutil.disk_usage(path)
    total = human_readable_size(usage.total)
    used = human_readable_size(usage.used)
    free = human_readable_size(usage.free)
    percent = usage.percent
    
    print(f"Disk usage for path: {path}")
    print(f"Total: {total}")
    print(f"Used: {used}")
    print(f"Free: {free}")
    print(f"Percent Used: {percent}%")
    base = Path(path)
    filename = 'disk_userd_per.txt'
    full_path = base / filename
    

    with open('full_path','a') as f:
        f.write(f"{datetime.datetime.now()}: Path: {path}, Total: {total}, Used: {used}, Free: {free}, Percent Used: {percent}%\n")
   



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Check disk usage for a specified path')
    parser.add_argument('path', type=str, nargs='?', default='/', help='Path to check disk usage (default: /)')
    args = parser.parse_args()

    disk_usage(args.path)
