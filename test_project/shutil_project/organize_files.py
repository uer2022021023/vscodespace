import shutil
from pathlib import Path
import mimetypes    

def organize_files_by_type(directory):
    directory = Path(directory)
    
    for file_path in directory.rglob('*'):
        if file_path.is_file():
            mime_type, _ = mimetypes.guess_type(file_path)

            if mime_type:
                main_type = mime_type.split('/')[0]
            else:
                main_type = 'unknown'
            
            target_dir = directory / main_type
            target_dir.mkdir(exist_ok=True)
            
            shutil.move(str(file_path), target_dir / file_path.name)
            print(f"Moved {file_path} to {target_dir / file_path.name}")


            