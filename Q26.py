# Q26: Demonstrate opening a file in append and read mode (a+)
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q26_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("Original line.\n")
        with open(path, "a+", encoding="utf-8") as handle:
            print("Mode:", handle.mode)
            handle.write("Appended using a+ mode.\n")
            handle.seek(0)
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
