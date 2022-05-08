from queue import Queue
from threading import Thread
import time

class WorkerQueue:
    def __init__(self, num_workers=4):
        self.queue = Queue()
        self.num_workers = num_workers
        self.workers = []
        self.running = False
    
    def add_task(self, func, *args, **kwargs):
        self.queue.put((func, args, kwargs))
    
    def worker(self):
        while self.running:
            try:
                func, args, kwargs = self.queue.get(timeout=1)
                func(*args, **kwargs)
                self.queue.task_done()
            except:
                continue
    
    def start(self):
        self.running = True
        for _ in range(self.num_workers):
            t = Thread(target=self.worker)
            t.daemon = True
            t.start()
            self.workers.append(t)
    
    def stop(self):
        self.running = False
        self.queue.join()
    
    def wait(self):
        self.queue.join()
