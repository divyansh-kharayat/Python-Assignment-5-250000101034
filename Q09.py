# Q09: Display lines containing a particular word
import os
import shutil
import tempfile

SAMPLE = "Hello World\nPython is easy to learn.\nFile handling in Python.\n"


def main():
    workdir = tempfile.mkdtemp(prefix="q09_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SAMPLE)
        word = input("Enter word to search: ").strip()
        print("Matching lines:")
        with open(path, "r", encoding="utf-8") as handle:
            for line in handle:
                if word.lower() in line.lower():
                    print(line, end="")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
