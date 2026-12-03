# Q47: Check whether a path represents a file or directory
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q47_")
    try:
        file_path = os.path.join(workdir, "sample.txt")
        dir_path = os.path.join(workdir, "sample_dir")
        with open(file_path, "w", encoding="utf-8") as handle:
            handle.write("data")
        os.makedirs(dir_path, exist_ok=True)
        print(file_path, "-> is file:", os.path.isfile(file_path), "is dir:", os.path.isdir(file_path))
        print(dir_path, "-> is file:", os.path.isfile(dir_path), "is dir:", os.path.isdir(dir_path))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
