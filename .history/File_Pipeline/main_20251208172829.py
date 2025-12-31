import os
import time
from collections import deque
from multiprocessing import Pool

from pipeline import FolderWatcher, TextProcessor


class Pipeline:
    def __init__(self, folder: str):
        self.folder = folder
        self.queue = deque()
        self.processor = TextProcessor()
        self.pool = Pool(3)
        self.results = []

    def start(self):
        watcher = FolderWatcher(self.folder, self.queue)
        watcher.start()

        print(f"[PIPELINE] Watching folder: {self.folder}\n")

        try:
            while True:

                # send new files to multiprocessing
                while self.queue:
                    file_obj = self.queue.popleft()
                    r = self.pool.apply_async(self.processor.process, (file_obj,))
                    self.results.append(r)

                # collect finished results
                for r in self.results[:]:
                    if r.ready():
                        print("[RESULT]", r.get())
                        self.results.remove(r)

                time.sleep(1)

        except KeyboardInterrupt:
            print("[PIPELINE] Stopping...")
            self.pool.terminate()
            self.pool.join()


if __name__ == "__main__":
    os.makedirs("Demo_Folder", exist_ok=True)

    print("Put text files inside Demo_Folder to see processing.\n")

    Pipeline("Demo_Folder").start()
