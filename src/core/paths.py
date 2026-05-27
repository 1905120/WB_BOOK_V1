from pathlib import Path as P

class PATH:

    def __init__(self):
        super().__init__()
        self._cwd = None
        self.runtime_path = [
            self.sys_data
        ]

    @property
    def cwd(self):
        return self._cwd if self._cwd is not None else P(__file__).resolve().parent

    @cwd.setter
    def cwd(self, dir):
        self._cwd = dir
    
    @property
    def src_dir(self):
        return self.cwd.parent

    @property
    def sys_data(self):
        return self.src_dir.parent / "data"






