# Q28: Change the file pointer position using seek()
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q28_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("Hello World")
        with open(path, "r", encoding="utf-8") as handle:
            handle.seek(6)
            print("Position after seek(6):", handle.tell())
            print("Remaining text:", handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
