# Q38: Convert lowercase letters to uppercase into another file
import os
import shutil
import tempfile

SAMPLE = "hello world\npython programming\n"


def main():
    workdir = tempfile.mkdtemp(prefix="q38_")
    try:
        source = os.path.join(workdir, "source.txt")
        target = os.path.join(workdir, "target.txt")
        with open(source, "w", encoding="utf-8") as handle:
            handle.write(SAMPLE)
        with open(source, "r", encoding="utf-8") as handle:
            contents = handle.read()
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(contents.upper())
        with open(target, "r", encoding="utf-8") as handle:
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
