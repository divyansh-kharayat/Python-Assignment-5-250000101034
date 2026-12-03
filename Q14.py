# Q14: Accept text from the user and store it in a file
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q14_")
    try:
        text = input("Enter text to store in file: ")
        path = os.path.join(workdir, "user_text.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        print("Text saved.")
        with open(path, "r", encoding="utf-8") as handle:
            print("Saved contents:", handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
