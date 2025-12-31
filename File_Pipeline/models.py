import os
from abc import ABC, abstractmethod
from typing import Generator
from logger import logger 

class MyFile:
    """Represents a file with custom repr"""
    def __init__(self, path: str):
        self.path = os.path.normpath(path)
        self.size = os.path.getsize(path) if os.path.exists(path) else 0
        
        logger.info(f"MyFile created → Path: {self.path}, Size: {self.size} bytes")

    def __repr__(self):
        return f"<MyFile path='{self.path}' size={self.size} bytes>"


class BaseProcessor(ABC):
    """Abstract processor with generator"""

    def read_lines(self, file_path: str) -> Generator[str, None, None]:
        """Generator: yields lines one by one"""
        try:
            with open(file_path, "r") as f:
                for line in f:
                    yield line.strip()
        except Exception as e:
            logger.error(f"Error reading file '{file_path}' → {e}")
            print(f"[ERROR] {e}")

    @abstractmethod
    def process(self, file: MyFile) -> dict:
        pass
