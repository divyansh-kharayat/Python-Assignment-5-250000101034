# Q40: Merge the contents of two text files into a third file
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q40_")
    try:
        first = os.path.join(workdir, "first.txt")
        second = os.path.join(workdir, "second.txt")
        merged = os.path.join(workdir, "merged.txt")
        with open(first, "w", encoding="utf-8") as handle:
            handle.write("Content of first file.\n")
        with open(second, "w", encoding="utf-8") as handle:
            handle.write("Content of second file.\n")
        with open(merged, "w", encoding="utf-8") as handle:
            for path in (first, second):
                with open(path, "r", encoding="utf-8") as source:
                    handle.write(source.read())
        with open(merged, "r", encoding="utf-8") as handle:
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
