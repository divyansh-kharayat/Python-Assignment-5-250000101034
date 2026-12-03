# Q17: Copy the contents of one text file into another file
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q17_")
    try:
        source = os.path.join(workdir, "source.txt")
        destination = os.path.join(workdir, "destination.txt")
        with open(source, "w", encoding="utf-8") as handle:
            handle.write("This content will be copied.\nSecond line.\n")
        with open(source, "r", encoding="utf-8") as handle:
            contents = handle.read()
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(contents)
        with open(destination, "r", encoding="utf-8") as handle:
            print("Copied contents:")
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
