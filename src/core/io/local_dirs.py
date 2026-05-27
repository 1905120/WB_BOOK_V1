from src.core.wrappers.io_wrppers import local_dir_wrap, manage_dir
from pathlib import Path as P
import shutil

@local_dir_wrap
def create_dir(f: P)-> bool :
    f.mkdir(exist_ok=True)

def do_copy_file(src, dest):
    try:
        shutil.copy2(src=src_p, dst=dest_p)
        return True
    except:
        return False

@local_dir_wrap
@manage_dir
def copy_path(main_fun: callable, src_p: P, dest_p: P)-> bool :
    if not dest_p:
        raise ValueError("destination mandatory")
    return main_fun(do_copy_file, src_p, dest_p)

def do_delete_file(src, dest):
    try:
        if src.is_file():
            src.unlink()
        else:
            shutil.rmtree(src)
        return True
    except:
        return False

@local_dir_wrap
@manage_dir
def delete_path(main_fun: callable, src_p: P, dummy)-> dict:
    main_fun(do_delete_file, src_p, src_p)


