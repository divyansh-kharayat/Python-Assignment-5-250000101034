# Q50: Create, write, read, close and delete a text file
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q50_")
    try:
        path = os.path.join(workdir, "lifecycle.txt")
        handle = open(path, "w", encoding="utf-8")
        handle.write("File lifecycle demonstration.\n")
        handle.close()
        with open(path, "r", encoding="utf-8") as reader:
            print("Contents:", reader.read())
        print("Closed after reading:", reader.closed)
        os.remove(path)
        print("File deleted, exists:", os.path.exists(path))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
