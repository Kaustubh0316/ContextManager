import os
import tempfile
import shutil
from contextlib import contextmanager


@contextmanager
def temp_workdir():
    original_dir = os.getcwd()
    temporary_dir = tempfile.mkdtemp()

    print("\n[CREATE] Temporary directory created:")
    print(temporary_dir)

    try:
        os.chdir(temporary_dir)
        print("[ENTER] Entered temporary directory")
        yield temporary_dir

    finally:
        try:
            os.chdir(original_dir)
            print("[RESTORE] Original directory restored")
        finally:
            shutil.rmtree(temporary_dir)
            print("[CLEANUP] Temporary directory deleted")
