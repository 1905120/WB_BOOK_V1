from copy import deepcopy, copy
from src.core.cache.singleton_cache import cache

def get_cache(key=None):
    return deepcopy(cache._get_val(key)) if key is not None else deepcopy(cache._get())

def set_cache(val, key=None):
    cache._set(key, val)

def update_cache(_dict):
    cache._update(_dict)


