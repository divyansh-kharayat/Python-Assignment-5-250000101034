# Q25: Demonstrate opening a file in write and read mode (w+)
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q25_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w+", encoding="utf-8") as handle:
            print("Mode:", handle.mode)
            handle.write("Written using w+ mode.\n")
            handle.seek(0)
            print("Read back:", handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
