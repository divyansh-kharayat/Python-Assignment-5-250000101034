# Q43: Rename an existing file using the os module
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q43_")
    try:
        old_path = os.path.join(workdir, "old_name.txt")
        new_path = os.path.join(workdir, "new_name.txt")
        with open(old_path, "w", encoding="utf-8") as handle:
            handle.write("data")
        os.rename(old_path, new_path)
        print("Renamed successfully.")
        print("Old exists:", os.path.exists(old_path))
        print("New exists:", os.path.exists(new_path))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
