# Q06: Count the total number of characters in a text file
import os
import shutil
import tempfile

SAMPLE = "Hello World\nPython is easy to learn.\nFile handling in Python.\n"


def main():
    workdir = tempfile.mkdtemp(prefix="q06_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SAMPLE)
        with open(path, "r", encoding="utf-8") as handle:
            contents = handle.read()
        print("Total characters =", len(contents))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
