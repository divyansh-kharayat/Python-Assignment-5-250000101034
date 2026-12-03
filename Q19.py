# Q19: Store the multiplication table of a number in a text file
import os
import shutil
import tempfile


def main():
    workdir = tempfile.mkdtemp(prefix="q19_")
    try:
        try:
            number = int(input("Enter a number: "))
        except ValueError:
            print("Invalid input. Please enter an integer.")
            return
        path = os.path.join(workdir, "table.txt")
        with open(path, "w", encoding="utf-8") as handle:
            for i in range(1, 11):
                handle.write("{} x {} = {}\n".format(number, i, number * i))
        with open(path, "r", encoding="utf-8") as handle:
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
