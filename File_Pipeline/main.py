import os
import time
from collections import deque
from multiprocessing import Pool
from pipeline import FolderWatcher, TextProcessor
from logger import logger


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
        logger.info(f"Started watching folder: {self.folder}")

        try:
            while True:

                # send new files to multiprocessing
                while self.queue:
                    file_obj = self.queue.popleft()
                    r = self.pool.apply_async(self.processor.process, (file_obj,))
                    self.results.append(r)
                    logger.info(f"Queued file for processing: {file_obj.path}")

                # collect finished results
                for r in self.results[:]:
                    if r.ready():
                        result = r.get()
                        print("[RESULT]", r.get())
                        logger.info(f"Result generated: {result}")
                        self.results.remove(r)

                time.sleep(1)

        except KeyboardInterrupt:
            print("[PIPELINE] Stopping...")
            logger.info("Pipeline stopped by user.")
            self.pool.terminate()
            self.pool.join()


if __name__ == "__main__":
    watch_dir = "./Demo_Folder"
    os.makedirs("Demo_Folder", exist_ok=True)
    existing = os.listdir(watch_dir)
    if existing:
        print(f"[INFO] Found {len(existing)} existing files — ready to process!\n")
        logger.info("Pipeline system started.")
    else:
        print("[INFO] Demo_Folder is empty. Add text files to start processing.\n")
        logger.info(" Demo_Folder is empty. Add text files to start processing")

    # print("Put text files inside Demo_Folder to see processing.\n")

    Pipeline("Demo_Folder").start()
