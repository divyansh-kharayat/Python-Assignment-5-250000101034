# Q30: Demonstrate close() and check whether a file is closed
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q30_")
    try:
        path = os.path.join(workdir, "sample.txt")
        handle = open(path, "w", encoding="utf-8")
        handle.write("Testing close().")
        print("Is file closed before close():", handle.closed)
        handle.close()
        print("Is file closed after close():", handle.closed)
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
