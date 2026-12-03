# Q45: Create a new directory using the os module
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q45_")
    try:
        new_dir = os.path.join(workdir, "new_directory")
        os.makedirs(new_dir, exist_ok=True)
        print("Directory created:", os.path.isdir(new_dir))
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
