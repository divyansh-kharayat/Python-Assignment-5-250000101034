# Q12: Write five student names into a text file
import os
import shutil
import tempfile

NAMES = ["Aarav", "Divyansh", "Ishita", "Karan", "Meera"]


def main():
    workdir = tempfile.mkdtemp(prefix="q12_")
    try:
        path = os.path.join(workdir, "students.txt")
        with open(path, "w", encoding="utf-8") as handle:
            for name in NAMES:
                handle.write(name + "\n")
        print("Student names written to file.")
        with open(path, "r", encoding="utf-8") as handle:
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
