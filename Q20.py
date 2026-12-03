# Q20: Store the first 100 natural numbers in a text file
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q20_")
    try:
        path = os.path.join(workdir, "natural.txt")
        with open(path, "w", encoding="utf-8") as handle:
            for number in range(1, 101):
                handle.write(str(number) + "\n")
        with open(path, "r", encoding="utf-8") as handle:
            lines = handle.readlines()
        print("Wrote", len(lines), "natural numbers.")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
