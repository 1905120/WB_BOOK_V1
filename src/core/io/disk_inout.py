from pathlib import Path as P
from sys import exit as EXIT
from src.core.wrappers.io_wrppers import disk_inout_wrap
from json import load as LOADJ, dump as DUMPJ

@disk_inout_wrap
def write_text(f: P, data = None)-> bool:
    f.write_text(data, encoding='utf-8')

@disk_inout_wrap
def read_text(f: P)-> str: 
    return f.read_text(encoding='utf-8')

@disk_inout_wrap
def read_json(f: P)-> dict:
    return LOADJ(f.as_posix())

@disk_inout_wrap
def write_json(f: P, data: dict, indent=4)-> bool:
    DUMPJ(data, f.as_posix(), indent=indent)
