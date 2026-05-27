
from src.core.cache.server_cache import set_cache, get_cache, update_cache
from src.core.server_config.default import ServerProperties, StateMetaData
from typing import Literal
from src.core.paths import PATH
from src.core.io.local_dirs import create_dir

class init(ServerProperties, StateMetaData, PATH):

    def __init__(self):
        super().__init__()
        self.server_cache = get_cache()

    def build_server_prop(self):
        server_prop = {}
        server_prop["system"] = {}
        server_prop["system"]["port"] = self.PORT
        server_prop["system"]["ip"] = self.IP
        server_prop["system"]["debug"] = self.DEBUG
        update_cache(server_prop)

    def build_state_meta_info(self):
        statemeta = self.get_metainfo
        update_cache(statemeta)

    def build_runtime_path(self):
        for path in self.runtime_path:
            create_dir(path)

def server(act:Literal["START", "STOP"]):
    match act:
        case "START":
            server_init = init()
            server_init.build_server_prop()
            server_init.build_state_meta_info()
            server_init.build_runtime_path()
    return






    
    