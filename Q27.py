# Q27: Display the current file pointer position using tell()
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q27_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("Hello World")
        with open(path, "r", encoding="utf-8") as handle:
            print("Initial position:", handle.tell())
            handle.read(5)
            print("After reading 5 characters:", handle.tell())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
