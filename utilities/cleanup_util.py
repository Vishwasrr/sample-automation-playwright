import shutil
from pathlib import Path


def clear_folder_contents(folder_path: Path):
    if not folder_path.exists():
        return

    for item in folder_path.iterdir():
        if item.is_file() or item.is_symlink():
            item.unlink()
        elif item.is_dir():
            shutil.rmtree(item)
