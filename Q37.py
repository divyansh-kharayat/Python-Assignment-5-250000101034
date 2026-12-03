# Q37: Display lines starting with a particular character
import os
import shutil
import tempfile

SAMPLE = "Apple\nBanana\nApricot\nCherry\nAvocado\n"


def main():
    workdir = tempfile.mkdtemp(prefix="q37_")
    try:
        path = os.path.join(workdir, "sample.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SAMPLE)
        char = input("Enter starting character: ").strip()
        if not char:
            print("Please enter a character.")
            return
        print("Matching lines:")
        with open(path, "r", encoding="utf-8") as handle:
            for line in handle:
                if line.startswith(char):
                    print(line, end="")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
