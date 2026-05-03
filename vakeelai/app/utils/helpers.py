"""
helpers.py — Utility functions used across the app.
"""
import os
from datetime import datetime


def format_file_size(size_bytes: int) -> str:
    """Convert bytes to human-readable string."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 ** 2:
        return f"{size_bytes / 1024:.1f} KB"
    else:
        return f"{size_bytes / (1024 ** 2):.1f} MB"


def format_date(dt: datetime) -> str:
    """Format a datetime object to a readable string."""
    if dt is None:
        return "—"
    return dt.strftime("%d %b %Y, %H:%M")


def safe_filename(name: str) -> str:
    """Strip special characters for safe use in filenames."""
    keep = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._- ")
    return "".join(c for c in name if c in keep).strip()


def truncate(text: str, max_len: int = 200) -> str:
    """Truncate text with ellipsis."""
    if not text:
        return ""
    return text[:max_len] + ("…" if len(text) > max_len else "")


def get_risk_color(risk_level: str) -> str:
    """Return a CSS color class for a risk level string."""
    mapping = {"Low": "green", "Medium": "orange", "High": "red"}
    return mapping.get(risk_level, "gray")
