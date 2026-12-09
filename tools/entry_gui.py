import multiprocessing
if __name__=="__main__":
    multiprocessing.freeze_support()
    import faulthandler
    import sys
    from pathlib import Path
    import traceback
    try:
        from effsuite.paths import get_effsuite_root
        path=get_effsuite_root()/"Logs"
    except Exception:
        # This log must also record a failed import of the package itself.
        path=Path.home()/"Documents/EffSuite/Logs"
    path.mkdir(parents=True,exist_ok=True)
    # A raw descriptor no Python object owns: it stays open through interpreter
    # shutdown, where PySide's exit cleanup can still crash. A file object from
    # the with block below was already closed then, and the crash went unlogged.
    import os
    faulthandler.enable(os.open(path/"gui_startup.log",os.O_WRONLY|os.O_APPEND|os.O_CREAT))
    with (path/"gui_startup.log").open("a",encoding="utf-8",buffering=1) as log:
        try:
            from effsuite.gui import main
            # Windows passes the file here when an associated .eff file is opened.
            result=main(sys.argv[1] if len(sys.argv)>1 else None)
        except Exception as exc:
            traceback.print_exc(file=log)
            if sys.platform=="win32":
                import ctypes
                ctypes.windll.user32.MessageBoxW(None,str(exc)+"\n\nDetails: "+str(path/"gui_startup.log"),"EffSuite could not start",16)
            raise
    raise SystemExit(result)
