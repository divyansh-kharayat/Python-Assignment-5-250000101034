# Q29: Read a file from a specified file pointer position
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q29_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("0123456789ABCDEF")
        try:
            position = int(input("Enter file position: "))
        except ValueError:
            print("Invalid input. Please enter an integer.")
            return
        with open(path, "r", encoding="utf-8") as handle:
            handle.seek(max(0, position))
            print("Data from position", position, ":", handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
