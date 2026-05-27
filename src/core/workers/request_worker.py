
from src.core.server_queue import queue
import time

SLEEP_TIME = 0.3

class worker:

    def __init__(self):
        self.next_task = None
        self._func = None
        self.request_obj = None
        self.response = None
        self.response_method = False
        self._snap_shot = {}
        self.self.user_queue = None
        self.post_init()

    def post_init(self):
        self._snap_shot = self.__dict__.copy()

    def reset(self):
        self.__dict__.update(self._snap_shot)

    def run(self):
        while True:
            self.get_task()
            self.parse_request()
            if self._func is not None:
                self.response = self._func(self.request_obj) if self.request_obj is not None else self._func()
                self.add_response()
                self.reset()
            time.sleep(SLEEP_TIME)
            
    def get_task(self):
        self.next_task = queue.get()
        
    def add_response(self):
        match self.response_method:
            case "RESPONSE-QUEUE":
                queue.add(self.response)
            case "SERVER-CACHE":
                pass
            case "UNIQUE-QUEUE" if self.user_queue is not None:
                self.user_queue.add(self.response)

    def parse_request(self):
        if self.next_task() is not None:
            match len(self.next_task()):
                case 1:
                    self._func = self.next_task()
                case 2:
                    self._func, self.request_obj = self.next_task()
                case 3:
                    self._func, self.request_obj, self.add_response_to_server_queue = self.next_task()
                case 4:
                    self._func, self.request_obj, self.add_response_to_server_queue, self.user_queue = self.next_task()
                case _:
                    self._func, self.request_obj = None
