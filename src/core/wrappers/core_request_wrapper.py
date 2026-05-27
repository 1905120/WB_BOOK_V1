
from functools import wraps
from flask import request

def core_func(_func):
    wraps(_func)
    def _exec(request):
        try:
            request_data = request.get_json()
            return _func(*args, **kwargs)
        except:
            return False
    return _exec
