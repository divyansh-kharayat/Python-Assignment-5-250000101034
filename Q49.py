# Q49: Rename a text file and then display its contents
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q49_")
    try:
        old_path = os.path.join(workdir, "original.txt")
        new_path = os.path.join(workdir, "renamed.txt")
        with open(old_path, "w", encoding="utf-8") as handle:
            handle.write("Contents after renaming.\n")
        os.rename(old_path, new_path)
        with open(new_path, "r", encoding="utf-8") as handle:
            print("Contents of renamed file:")
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
