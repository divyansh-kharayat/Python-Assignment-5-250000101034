# Q22: Demonstrate opening a file in write mode (w)
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q22_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            print("Opened in write mode:", handle.mode)
            handle.write("This file was opened in write mode.\n")
        with open(path, "r", encoding="utf-8") as handle:
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
