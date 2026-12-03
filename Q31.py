# Q31: Count the number of vowels in a text file
import os
import shutil
import tempfile

SAMPLE = "Hello World\nPython is easy to learn.\n"


def main():
    workdir = tempfile.mkdtemp(prefix="q31_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SAMPLE)
        with open(path, "r", encoding="utf-8") as handle:
            contents = handle.read()
        count = sum(1 for char in contents.lower() if char in "aeiou")
        print("Number of vowels =", count)
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
