from pathlib import Path
import shutil

CATEGORIES = {
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".ppt", ".pptx"},
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"},
    "Spreadsheets": {".csv", ".xls", ".xlsx"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Audio": {".mp3", ".wav", ".m4a", ".flac"},
    "Video": {".mp4", ".mov", ".mkv", ".avi"},
    "Code": {".py", ".ipynb", ".js", ".html", ".css", ".java", ".cpp"},
}

def category_for(path: Path) -> str:
    suffix = path.suffix.lower()
    return next((name for name, exts in CATEGORIES.items() if suffix in exts), "Other")

def unique_path(path: Path) -> Path:
    if not path.exists():
        return path
    for number in range(1, 10000):
        candidate = path.with_name(f"{path.stem}_{number}{path.suffix}")
        if not candidate.exists():
            return candidate
    raise FileExistsError(f"Could not find a free name for {path.name}")

def plan(folder: str | Path) -> list[tuple[Path, Path]]:
    root = Path(folder).expanduser()
    if not root.exists() or not root.is_dir():
        raise ValueError("Please choose an existing folder.")
    moves = []
    for source in sorted(root.iterdir()):
        if source.is_file():
            destination = root / category_for(source) / source.name
            moves.append((source, unique_path(destination)))
    return moves

def organize(moves: list[tuple[Path, Path]]) -> int:
    completed = 0
    for source, destination in moves:
        if not source.is_file():
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination = unique_path(destination)
        shutil.move(str(source), str(destination))
        completed += 1
    return completed
