# Q41: Check whether a specified file exists
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q41_")
    try:
        path = os.path.join(workdir, "sample.txt")
        print("Before creation, exists:", os.path.exists(path))
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("data")
        print("After creation, exists:", os.path.exists(path))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
