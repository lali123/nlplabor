from pathlib import Path

def organize_files(directory_path):
    base_path = Path(directory_path)
    for file in base_path.iterdir():
        if file.is_file():
            target_dir = base_path / file.suffix.strip('.')
            target_dir.mkdir(exist_ok=True)
            file.rename(target_dir / file.name)
