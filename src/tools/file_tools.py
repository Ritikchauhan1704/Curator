import os
import shutil
import stat
from pathlib import Path
from datetime import datetime
from typing import Optional
import fnmatch


def list_files(directory: str = ".", include_hidden: bool = False, pattern: str = None) -> dict:
    """
    Lists all files in the specified directory.
    
    Args:
        directory: Directory path to list (default: current directory)
        include_hidden: Whether to include hidden files (starting with .)
        pattern: Optional glob pattern to filter files (e.g., "*.py", "*.txt")
    
    Returns:
        Dictionary with files list or error
    """
    print(f"\n🔍 Scanning directory: {directory}")
    try:
        path = Path(directory).resolve()
        if not path.exists():
            return {"error": f"Directory '{directory}' does not exist"}
        
        files = []
        dirs = []
        
        for item in path.iterdir():
            name = item.name
            
            if not include_hidden and name.startswith('.'):
                continue
            if pattern and not fnmatch.fnmatch(name, pattern):
                continue
            
            if item.is_file():
                files.append({
                    "name": name,
                    "size": item.stat().st_size,
                    "extension": item.suffix or "none"
                })
            elif item.is_dir():
                dirs.append(name)
        
        return {
            "directory": str(path),
            "files": files,
            "folders": dirs,
            "total_files": len(files),
            "total_folders": len(dirs)
        }
    except Exception as e:
        return {"error": str(e)}


def create_folder(folder_name: str, parent_directory: str = ".") -> dict:
    """
    Creates a new folder if it doesn't exist.
    
    Args:
        folder_name: Name of the folder to create
        parent_directory: Parent directory path (default: current directory)
    
    Returns:
        Dictionary with status and message
    """
    print(f"\n📁 Creating folder: {folder_name}")
    try:
        path = Path(parent_directory) / folder_name
        
        if path.exists():
            return {"status": "exists", "message": f"Folder '{folder_name}' already exists", "path": str(path.resolve())}
        
        path.mkdir(parents=True, exist_ok=True)
        return {"status": "success", "message": f"Created folder '{folder_name}'", "path": str(path.resolve())}
    except Exception as e:
        return {"error": str(e)}


def move_file(source: str, destination: str) -> dict:
    """
    Moves a file or folder to a new location.
    
    Args:
        source: Path to the file or folder to move
        destination: Destination path or folder
    
    Returns:
        Dictionary with status and message
    """
    print(f"\n📦 Moving: {source} → {destination}")
    try:
        src_path = Path(source)
        
        if not src_path.exists():
            return {"error": f"Source '{source}' does not exist"}
        
        dest_path = Path(destination)
        
        if dest_path.is_dir():
            dest_path = dest_path / src_path.name
        else:
            dest_path.parent.mkdir(parents=True, exist_ok=True)
        
        shutil.move(str(src_path), str(dest_path))
        return {"status": "success", "message": f"Moved '{source}' to '{destination}'", "new_path": str(dest_path.resolve())}
    except Exception as e:
        return {"error": str(e)}


def rename_file(source: str, new_name: str) -> dict:
    """
    Renames a file or folder.
    
    Args:
        source: Path to the file or folder to rename
        new_name: New name for the file or folder (not a path)
    
    Returns:
        Dictionary with status and message
    """
    print(f"\n✏️ Renaming: {source} → {new_name}")
    try:
        src_path = Path(source)
        
        if not src_path.exists():
            return {"error": f"'{source}' does not exist"}
        
        new_path = src_path.parent / new_name
        
        if new_path.exists():
            return {"error": f"'{new_name}' already exists in the same directory"}
        
        src_path.rename(new_path)
        return {"status": "success", "message": f"Renamed '{source}' to '{new_name}'", "new_path": str(new_path.resolve())}
    except Exception as e:
        return {"error": str(e)}


def delete_file(path: str, force: bool = False) -> dict:
    """
    Deletes a file or empty folder.
    
    Args:
        path: Path to the file or folder to delete
        force: If True, delete non-empty folders recursively
    
    Returns:
        Dictionary with status and message
    """
    print(f"\n🗑️ Deleting: {path}")
    try:
        target = Path(path)
        
        if not target.exists():
            return {"error": f"'{path}' does not exist"}
        
        if target.is_file():
            target.unlink()
            return {"status": "success", "message": f"Deleted file '{path}'"}
        elif target.is_dir():
            if force:
                shutil.rmtree(target)
                return {"status": "success", "message": f"Deleted folder '{path}' and all contents"}
            else:
                try:
                    target.rmdir()
                    return {"status": "success", "message": f"Deleted empty folder '{path}'"}
                except OSError:
                    return {"error": f"Folder '{path}' is not empty. Use force=True to delete with contents."}
    except Exception as e:
        return {"error": str(e)}


def copy_file(source: str, destination: str) -> dict:
    """
    Copies a file or folder to a new location.
    
    Args:
        source: Path to the file or folder to copy
        destination: Destination path
    
    Returns:
        Dictionary with status and message
    """
    print(f"\n📋 Copying: {source} → {destination}")
    try:
        src_path = Path(source)
        
        if not src_path.exists():
            return {"error": f"Source '{source}' does not exist"}
        
        dest_path = Path(destination)
        
        if dest_path.is_dir():
            dest_path = dest_path / src_path.name
        
        if src_path.is_file():
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(str(src_path), str(dest_path))
            return {"status": "success", "message": f"Copied file to '{destination}'", "new_path": str(dest_path.resolve())}
        elif src_path.is_dir():
            shutil.copytree(str(src_path), str(dest_path))
            return {"status": "success", "message": f"Copied folder to '{destination}'", "new_path": str(dest_path.resolve())}
    except Exception as e:
        return {"error": str(e)}


def search_files(query: str, directory: str = ".", recursive: bool = True) -> dict:
    """
    Searches for files matching a pattern.
    
    Args:
        query: Search pattern (supports wildcards like *.py, test*.txt)
        directory: Directory to search in (default: current)
        recursive: Whether to search subdirectories
    
    Returns:
        Dictionary with matching files
    """
    print(f"\n🔍 Searching for: {query}")
    try:
        base = Path(directory).resolve()
        
        if not base.exists():
            return {"error": f"Directory '{directory}' does not exist"}
        
        matches = []
        
        if recursive:
            for item in base.rglob(query):
                matches.append({
                    "name": item.name,
                    "path": str(item.relative_to(base)),
                    "type": "file" if item.is_file() else "folder"
                })
        else:
            for item in base.glob(query):
                matches.append({
                    "name": item.name,
                    "path": str(item.relative_to(base)),
                    "type": "file" if item.is_file() else "folder"
                })
        
        return {
            "query": query,
            "directory": str(base),
            "matches": matches,
            "total_found": len(matches)
        }
    except Exception as e:
        return {"error": str(e)}


def get_file_info(path: str) -> dict:
    """
    Gets detailed information about a file or folder.
    
    Args:
        path: Path to the file or folder
    
    Returns:
        Dictionary with file metadata
    """
    print(f"\n📊 Getting info: {path}")
    try:
        target = Path(path)
        
        if not target.exists():
            return {"error": f"'{path}' does not exist"}
        
        stat_info = target.stat()
        
        info = {
            "name": target.name,
            "path": str(target.resolve()),
            "type": "file" if target.is_file() else "folder",
            "size_bytes": stat_info.st_size,
            "size_human": _format_size(stat_info.st_size),
            "created": datetime.fromtimestamp(stat_info.st_ctime).isoformat(),
            "modified": datetime.fromtimestamp(stat_info.st_mtime).isoformat(),
            "extension": target.suffix if target.is_file() else None,
        }
        
        if target.is_dir():
            files = list(target.iterdir())
            info["contents_count"] = len(files)
            info["files_count"] = sum(1 for f in files if f.is_file())
            info["folders_count"] = sum(1 for f in files if f.is_dir())
        
        return info
    except Exception as e:
        return {"error": str(e)}


def bulk_organize(directory: str = ".") -> dict:
    """
    Automatically organizes files by their extension into categorized folders.
    
    Categories:
    - Images: .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp, .ico
    - Documents: .pdf, .doc, .docx, .txt, .rtf, .odt, .xls, .xlsx, .ppt, .pptx
    - Code: .py, .js, .ts, .html, .css, .json, .xml, .yaml, .yml, .md
    - Audio: .mp3, .wav, .flac, .aac, .ogg, .m4a
    - Video: .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm
    - Archives: .zip, .rar, .7z, .tar, .gz, .bz2
    - Other: everything else
    
    Args:
        directory: Directory to organize (default: current)
    
    Returns:
        Dictionary with organization results
    """
    print(f"\n🗂️ Organizing files in: {directory}")
    
    categories = {
        "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"},
        "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".xls", ".xlsx", ".ppt", ".pptx"},
        "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".xml", ".yaml", ".yml", ".md", ".sh", ".bat"},
        "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"},
        "Video": {".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"},
        "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"},
    }
    
    try:
        base = Path(directory).resolve()
        
        if not base.exists():
            return {"error": f"Directory '{directory}' does not exist"}
        
        moved = []
        errors = []
        
        for item in base.iterdir():
            # Skip hidden files, folders, and category folders
            if item.name.startswith('.') or item.is_dir():
                continue
            
            ext = item.suffix.lower()
            category = "Other"
            
            for cat_name, extensions in categories.items():
                if ext in extensions:
                    category = cat_name
                    break
            
            cat_folder = base / category
            cat_folder.mkdir(exist_ok=True)
            
            dest = cat_folder / item.name
            try:
                shutil.move(str(item), str(dest))
                moved.append({"file": item.name, "category": category})
            except Exception as e:
                errors.append({"file": item.name, "error": str(e)})
        
        return {
            "status": "success",
            "directory": str(base),
            "organized": moved,
            "total_organized": len(moved),
            "errors": errors if errors else None
        }
    except Exception as e:
        return {"error": str(e)}


def read_file(path: str, max_lines: int = 100) -> dict:
    """
    Reads the content of a text file.
    
    Args:
        path: Path to the file to read
        max_lines: Maximum number of lines to read (default: 100)
    
    Returns:
        Dictionary with file content or error
    """
    print(f"\n📖 Reading file: {path}")
    try:
        target = Path(path)
        
        if not target.exists():
            return {"error": f"File '{path}' does not exist"}
        
        if not target.is_file():
            return {"error": f"'{path}' is not a file"}
        
        with open(target, 'r', encoding='utf-8', errors='replace') as f:
            lines = []
            for i, line in enumerate(f):
                if i >= max_lines:
                    break
                lines.append(line.rstrip('\n\r'))
        
        return {
            "path": str(target.resolve()),
            "content": "\n".join(lines),
            "lines_read": len(lines),
            "truncated": len(lines) >= max_lines
        }
    except Exception as e:
        return {"error": str(e)}


def write_file(path: str, content: str, append: bool = False) -> dict:
    """
    Writes content to a file.
    
    Args:
        path: Path to the file to write
        content: Content to write
        append: If True, append to file instead of overwriting
    
    Returns:
        Dictionary with status
    """
    print(f"\n✍️ Writing to file: {path}")
    try:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        
        mode = 'a' if append else 'w'
        with open(target, mode, encoding='utf-8') as f:
            f.write(content)
        
        return {
            "status": "success",
            "path": str(target.resolve()),
            "mode": "appended" if append else "written",
            "bytes_written": len(content.encode('utf-8'))
        }
    except Exception as e:
        return {"error": str(e)}


def _format_size(size_bytes: int) -> str:
    """Format file size in human-readable form."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} PB"


ALL_TOOLS = [
    list_files,
    create_folder,
    move_file,
    rename_file,
    delete_file,
    copy_file,
    search_files,
    get_file_info,
    bulk_organize,
    read_file,
    write_file,
]
