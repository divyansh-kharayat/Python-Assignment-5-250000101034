# Q03: Read only the first 10 characters from a file
import os
import shutil
import tempfile

SAMPLE = "Hello World\nPython is easy to learn.\nFile handling in Python.\n"


def main():
    workdir = tempfile.mkdtemp(prefix="q03_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SAMPLE)
        with open(path, "r", encoding="utf-8") as handle:
            print("First 10 characters:", repr(handle.read(10)))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
