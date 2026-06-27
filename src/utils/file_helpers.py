"""File and path manipulation utilities."""

import csv
import io
import json
import os
from typing import Any, Dict, List, Optional


def get_file_extension(filepath: str) -> str:
    """Get the file extension (without the dot)."""
    _, ext = os.path.splitext(filepath)
    return ext.lstrip(".")


def normalize_path(filepath: str) -> str:
    """Normalize a file path (resolve .., ., and redundant separators)."""
    return os.path.normpath(filepath)


def is_hidden_file(filepath: str) -> bool:
    """Check if a file is hidden (starts with a dot)."""
    basename = os.path.basename(filepath)
    return basename.startswith(".") and basename != "."


def human_readable_size(size_bytes: int) -> str:
    """Convert a file size in bytes to a human-readable string."""
    if size_bytes < 0:
        raise ValueError("size cannot be negative")
    if size_bytes == 0:
        return "0 B"
    units = ["B", "KB", "MB", "GB", "TB", "PB"]
    i = 0
    size = float(size_bytes)
    while size >= 1024 and i < len(units) - 1:
        size /= 1024
        i += 1
    if size == int(size):
        return f"{int(size)} {units[i]}"
    return f"{size:.2f} {units[i]}"


def parse_csv_string(csv_string: str, delimiter: str = ",") -> List[List[str]]:
    """Parse a CSV-formatted string into a list of rows."""
    reader = csv.reader(io.StringIO(csv_string), delimiter=delimiter)
    return [row for row in reader]


def dict_to_csv_string(data: List[Dict[str, Any]], delimiter: str = ",") -> str:
    """Convert a list of dictionaries to a CSV-formatted string."""
    if not data:
        return ""
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=data[0].keys(), delimiter=delimiter)
    writer.writeheader()
    writer.writerows(data)
    return output.getvalue()


def safe_json_loads(json_string: str, default: Any = None) -> Any:
    """Safely parse a JSON string, returning a default on failure."""
    try:
        return json.loads(json_string)
    except (json.JSONDecodeError, TypeError):
        return default


def split_path_components(filepath: str) -> List[str]:
    """Split a file path into its individual components."""
    parts: List[str] = []
    path = os.path.normpath(filepath)
    while True:
        head, tail = os.path.split(path)
        if tail:
            parts.insert(0, tail)
        elif head and head != path:
            path = head
            continue
        else:
            if head:
                parts.insert(0, head)
            break
        path = head
    return parts


def ensure_extension(filepath: str, extension: str) -> str:
    """Ensure a file path has the specified extension."""
    if not extension.startswith("."):
        extension = "." + extension
    if not filepath.endswith(extension):
        return filepath + extension
    return filepath


def generate_unique_filename(base_name: str, existing: List[str]) -> str:
    """Generate a unique filename by appending a counter if needed."""
    if base_name not in existing:
        return base_name
    name, ext = os.path.splitext(base_name)
    counter = 1
    while True:
        candidate = f"{name}_{counter}{ext}"
        if candidate not in existing:
            return candidate
        counter += 1
