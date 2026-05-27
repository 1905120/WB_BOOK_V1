from functools import wraps
from pathlib import Path as P

def disk_inout_wrap(_func):
    def _run(*args, **kwargs):
        res, data = False, None
        try:
            data = _func(*args, **kwargs)
            res = True
        except PermissionError:
            pass
        except ValueError:
            pass
        except Exception as e:
            pass
        finally:
            pass
        return res, data if data is not None else None
    return _run

def local_dir_wrap(_func):
    def _run(*args, **kwargs):
        res, data = False, None
        try:
            data = _func(*args, **kwargs)
            res = True
        except PermissionError:
            pass
        except ValueError:
            pass
        except Exception as e:
            pass
        finally:
            pass
        return res, data if data is not None else None
    return _run

def manage_dir(_func):
    @wraps(_func)
    def _run(src, dest=None):
        def main_fun(sub, src, dest=None):
            if not isinstance(src, P) or not isinstance(dest, P):
                raise ValueError("Invalid path type")
            match src.exists():
                case True if src_d.is_file():
                    res = sub(src_d, dest_p)
                    if not res:
                        raise Exception(f"Unable to copy {src_d}")
                case True if src_d.is_file():
                    failed = {}
                    for f in src_d.iterdir():
                        if not sub(f, dest_p):
                            failed[f : False]
                    return failed
        return _func(main_fun, src, dest)
    return _run
