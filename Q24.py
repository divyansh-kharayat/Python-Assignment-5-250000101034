# Q24: Demonstrate opening a file in read and write mode (r+)
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q24_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("Initial content.\n")
        with open(path, "r+", encoding="utf-8") as handle:
            print("Mode:", handle.mode)
            data = handle.read()
            print("Read:", data)
            handle.write("Added with r+ mode.\n")
        with open(path, "r", encoding="utf-8") as handle:
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
