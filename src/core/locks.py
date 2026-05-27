
from threading import Lock


class Locks:

    locks = False
    obj = None
    master_lock = Lock()

    def __new__(cls):
        if cls.obj is None:
            with cls.master_lock:
                if cls.obj is None:
                    cls.obj = super().__new__(cls)
        return cls.obj

    def __init__(self):
        if locks:
            return
        self.cache_lock = Lock()

LOCK = Locks()
