"""
models.py
Data models for converted files
"""
from dataclasses import dataclass
from typing import Optional

@dataclass
class ConvertedFile:
    filename: str
    filetype: str  # 'epub' or 'pdf'
    data: bytes
    converted_from: str  # 'epub' or 'pdf'
    settings: Optional[dict] = None
