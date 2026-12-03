# Q11: Create a new text file and write a welcome message
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q11_")
    try:
        path = os.path.join(workdir, "welcome.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("Welcome to Python file handling!")
        print("File created at:", path)
        with open(path, "r", encoding="utf-8") as handle:
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
