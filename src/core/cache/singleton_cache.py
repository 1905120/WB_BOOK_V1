from threading import Lock

class Cache:
    obj = None
    _cache = None
    LOCK = Lock()
    def __new__(cls):
        if cls.obj is None:
            with cls.LOCK:
                if cls.obj is None:
                        cls.obj = super().__new__(cls)
        return cls.obj
    def __init__(self):
        if self._cache is None:
            self._cache = {}

    def _get(self):
        return self._cache
    
    def _get_val(self, key):
        return self._cache[key]
    
    def _set(self, key, value):
        if not key:
            self._cache = value
        else:
            self._cache[key] = value

    def _update(self, _dict):
        self._cache.update(_dict)

cache = Cache()
