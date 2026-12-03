# Q32: Count uppercase and lowercase letters in a file
import os
import shutil
import tempfile

SAMPLE = "Hello World\nPython is Easy TO Learn.\n"


def main():
    workdir = tempfile.mkdtemp(prefix="q32_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SAMPLE)
        with open(path, "r", encoding="utf-8") as handle:
            contents = handle.read()
        upper = sum(1 for char in contents if char.isupper())
        lower = sum(1 for char in contents if char.islower())
        print("Uppercase letters =", upper)
        print("Lowercase letters =", lower)
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
