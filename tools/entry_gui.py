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
    with (path/"gui_startup.log").open("a",encoding="utf-8",buffering=1) as log:
        faulthandler.enable(log)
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
