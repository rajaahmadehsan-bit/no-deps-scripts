"""Extension -> category mapping."""

from __future__ import annotations

from pathlib import Path

DEFAULT_RULES: dict[str, tuple[str, ...]] = {
    "Images": (".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"),
    "Documents": (".pdf", ".doc", ".docx", ".txt", ".md", ".odt", ".rtf"),
    "Spreadsheets": (".csv", ".xls", ".xlsx", ".ods"),
    "Archives": (".zip", ".tar", ".gz", ".7z", ".rar"),
    "Audio": (".mp3", ".wav", ".flac", ".ogg"),
    "Video": (".mp4", ".mkv", ".mov", ".avi"),
    "Code": (".py", ".js", ".ts", ".html", ".css", ".json", ".sh"),
}

OTHER = "Other"


def category_for(path: Path, rules: dict[str, tuple[str, ...]] = DEFAULT_RULES) -> str:
    """Return the category name for ``path`` based on its extension."""
    ext = path.suffix.lower()
    for category, extensions in rules.items():
        if ext in extensions:
            return category
    return OTHER
