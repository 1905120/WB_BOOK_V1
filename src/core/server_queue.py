
from queue import Queue
from threading import Lock


class Q:
    obj = None
    request_queue = None
    reqponse_queue = None
    master_lock = Lock()
    def __new__(cls):
        if cls.obj is None:
            with cls.master_lock:
                if cls.obj is None:
                    cls.obj = super().__new__(cls)
        return cls.obj

    def __init__(self):
        if self.obj is None:
            self.reqponse_queue = Queue()
            self.request_queue = Queue()

queue = Q()

