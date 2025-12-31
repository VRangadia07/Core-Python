import os
import time
import threading
import logging
from collections import deque
from multiprocessing import Pool
from typing import Deque
from functools import wraps
from logger import logger
from models import MyFile, BaseProcessor

# ---------------------- DECORATOR ----------------------
def log(func):
    @wraps(func)
    def inner(*args, **kwargs):
        logging.info(f"Running {func.__name__}")
        print(f"[LOG] Running {func.__name__}")
        return func(*args, **kwargs)
    return inner

# Processor
class TextProcessor(BaseProcessor):
    """Polymorphic implementation"""

    @log
    def process(self, file: MyFile) -> dict:
        total_words = 0
        total_lines = 0

        for line in self.read_lines(file.path):
            total_lines += 1
            total_words += len(line.split())

        result = {
            "file": file.path,
            "lines": total_lines,
            "words": total_words
        }
        
        logger.info(f"Processed file: {file.path} → {result}")
        return result


#  Thread Watcher
class FolderWatcher(threading.Thread):
    """Thread to watch folder"""

    def __init__(self, folder: str, queue: Deque):
        super().__init__(daemon=True)
        self.folder = folder
        self.queue = queue
        self.seen = set()

    def run(self):
        while True:
            files = [os.path.join(self.folder, f) for f in os.listdir(self.folder)]

            new_files = [
                f for f in files
                if os.path.isfile(f) and f not in self.seen
            ]

            for f in new_files:
                print(f"[WATCHER] New file → {f}")
                logger.info(f"New file detected: {f}")
                self.queue.append(MyFile(f))
                self.seen.add(f)

            time.sleep(1)
