# Q13: Write multiple lines into a file using writelines()
import os
import shutil
import tempfile

LINES = ["First line\n", "Second line\n", "Third line\n"]


def main():
    workdir = tempfile.mkdtemp(prefix="q13_")
    try:
        path = os.path.join(workdir, "lines.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.writelines(LINES)
        print("Lines written using writelines().")
        with open(path, "r", encoding="utf-8") as handle:
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
