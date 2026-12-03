# Q23: Demonstrate opening a file in append mode (a)
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q23_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("First line.\n")
        with open(path, "a", encoding="utf-8") as handle:
            print("Opened in append mode:", handle.mode)
            handle.write("Appended line.\n")
        with open(path, "r", encoding="utf-8") as handle:
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
