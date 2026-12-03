# Q21: Demonstrate opening a file in read mode (r)
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q21_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("Read mode demonstration.\n")
        with open(path, "r", encoding="utf-8") as handle:
            print("Opened in read mode:", handle.mode)
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
