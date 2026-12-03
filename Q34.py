# Q34: Count occurrences of a particular word in a text file
import os
import shutil
import tempfile

SAMPLE = "Python is great. Python is easy. Learning Python is fun.\n"


def main():
    workdir = tempfile.mkdtemp(prefix="q34_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SAMPLE)
        word = input("Enter word to count: ").strip()
        with open(path, "r", encoding="utf-8") as handle:
            words = handle.read().split()
        count = sum(1 for token in words if token.lower() == word.lower())
        print("Occurrences of '{}' =".format(word), count)
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
