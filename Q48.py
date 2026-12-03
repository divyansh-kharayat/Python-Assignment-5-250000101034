# Q48: Demonstrate os.path.exists() and os.path.getsize()
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q48_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("Hello Python")
        print("Path exists:", os.path.exists(path))
        print("Size in bytes:", os.path.getsize(path))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
