# Q33: Count digits and special characters in a text file
import os
import shutil
import tempfile

SAMPLE = "Hello123 World! @2024 #Python.\n"


def main():
    workdir = tempfile.mkdtemp(prefix="q33_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SAMPLE)
        with open(path, "r", encoding="utf-8") as handle:
            contents = handle.read()
        digits = sum(1 for char in contents if char.isdigit())
        special = sum(1 for char in contents if not char.isalnum() and not char.isspace())
        print("Digits =", digits)
        print("Special characters =", special)
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
