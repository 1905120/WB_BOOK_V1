from dataclasses import dataclass, field
from typing import Dict

@dataclass
class ServerProperties:
    def __init__(self):
        super().__init__()

    PORT:int = 8000
    IP:str = 'localhost'
    DEBUG:bool = False
    
    
class StateMetaData:

    def __init__(self):
        super().__init__()

    def init_metainfo(self, cust_id: str):
        return {
            cust_id: {
                "business": None,
                "current-state": None
            }
        }


    @property
    def get_metainfo(self):
        return {
            "state-meta-info": {

            }
        }

    