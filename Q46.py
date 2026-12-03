# Q46: Display all filenames present in a specified directory
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q46_")
    try:
        for name in ("alpha.txt", "beta.txt", "gamma.txt"):
            with open(os.path.join(workdir, name), "w", encoding="utf-8") as handle:
                handle.write("data")
        print("Files in directory:")
        for name in os.listdir(workdir):
            print(name)
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
