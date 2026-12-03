# Q42: Display the name and other information of a file
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q42_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("File information demonstration.")
        info = os.stat(path)
        print("File name:", os.path.basename(path))
        print("Full path:", os.path.abspath(path))
        print("Size (bytes):", info.st_size)
        print("Is a file:", os.path.isfile(path))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
