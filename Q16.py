# Q16: Difference between write mode and append mode
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q16_")
    try:
        write_path = os.path.join(workdir, "write_mode.txt")
        append_path = os.path.join(workdir, "append_mode.txt")
        with open(write_path, "w", encoding="utf-8") as handle:
            handle.write("Original content.\n")
        with open(append_path, "w", encoding="utf-8") as handle:
            handle.write("Original content.\n")
        with open(write_path, "w", encoding="utf-8") as handle:
            handle.write("New content overwrote the file.\n")
        with open(append_path, "a", encoding="utf-8") as handle:
            handle.write("This line was appended.\n")
        with open(write_path, "r", encoding="utf-8") as handle:
            print("Write mode result:")
            print(handle.read())
        with open(append_path, "r", encoding="utf-8") as handle:
            print("Append mode result:")
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
