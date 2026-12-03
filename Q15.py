# Q15: Append additional text to an existing file
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q15_")
    try:
        path = os.path.join(workdir, "notes.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("Original text.\n")
        with open(path, "a", encoding="utf-8") as handle:
            handle.write("Appended text.\n")
        with open(path, "r", encoding="utf-8") as handle:
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
