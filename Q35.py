# Q35: Search for a specific word in a file
import os
import shutil
import tempfile

SAMPLE = "Python is great. Python is easy. Learning Python is fun.\n"


def main():
    workdir = tempfile.mkdtemp(prefix="q35_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SAMPLE)
        word = input("Enter word to search: ").strip()
        with open(path, "r", encoding="utf-8") as handle:
            contents = handle.read().lower()
        if word.lower() in contents:
            print("The word '{}' exists in the file.".format(word))
        else:
            print("The word '{}' does not exist in the file.".format(word))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
