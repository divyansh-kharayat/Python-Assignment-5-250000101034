# Q44: Delete an existing file using the os module
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q44_")
    try:
        path = os.path.join(workdir, "to_delete.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("data")
        print("Before deletion, exists:", os.path.exists(path))
        os.remove(path)
        print("After deletion, exists:", os.path.exists(path))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
