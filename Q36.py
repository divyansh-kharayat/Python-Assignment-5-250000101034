# Q36: Find the longest word in a text file
import os
import shutil
import tempfile

SAMPLE = "Python programming is interesting and educational.\n"


def main():
    workdir = tempfile.mkdtemp(prefix="q36_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SAMPLE)
        with open(path, "r", encoding="utf-8") as handle:
            words = handle.read().split()
        if not words:
            print("The file has no words.")
            return
        longest = max(words, key=len)
        print("Longest word:", longest)
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
