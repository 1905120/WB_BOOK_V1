from src.core.wrappers.core_request_wrapper import core_func
from flask import request
from src.core.cache.server_cache import get_cache, set_cache
from src.core.server_config.default import StateMetaData
import importlib
from dataclasses import asdict

class CORE_TEMPLATE:

    def __init__(self):
        self.current_state = None
        self.next_state = None

    def getDict(self, dataclass, reverse=False):
        formatted_data = asdict(dataclass)
        if not reverse:
            return formatted_data
        else:
            return { v : k for k, v in formatted_data.items() }


    def update_state(self, request):
        
        state_meta_info = get_cache("state-meta-info")

        #find business
        business = state_meta_info[request.phn]["business"] if request.phn in state_meta_info else request.business

        business_cache_key_module = importlib.import_module(f'src.business.{business.lower()}.cache_keys')
        cache_key_mod = business_cache_key_module.CACHE_KEY()
        cache_key_key_value = self.getDict(cache_key_mod)
        cache_key_value_key = self.getDict(cache_key_mod, reverse=True)

        #find prev state
        if request.phn not in state_meta_info:
            prev_state_index = -1
            state_meta_info[request.phn] = {}
        else:
            prev_state = state_meta_info["current-state"]
            prev_state_key = cache_key_value_key[prev_state]
            prev_state_index = int(prev_state_key.split("_")[-1])

        #set current state
        current_state_index = prev_state_index + 1
        current_state_key = f'{business.upper()}_STATE_{str(current_state_index)}'
        current_state = cache_key_key_value[current_state_key]
            
        #update request
        if not hasattr(request, "business"):
            setattr(request, 'business', business) 
        if not hasattr(request, "current_state"):
            setattr(request, 'current_state', current_state) 

        #update cache
        state_meta_info[request.phn]["business"] = business
        state_meta_info[request.phn]["current-state"] = current_state  
        
        set_cache(state_meta_info, "state-meta-info")

    def session_process(self):

        #load session

        

        pass

class Execute(CORE_TEMPLATE):

    def __init__(self):
        self.request = type("request", (object, ), request.get_json())
    
    def execute(self):

        self.update_state(self.request)

        self.session_process(req)

def process_request():

    exec = Execute()

    exec.execute()
