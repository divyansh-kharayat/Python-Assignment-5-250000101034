# Q18: Write student details into a file
import os
import shutil
import tempfile

STUDENTS = [
    {"name": "Divyansh", "roll": 250000101034, "marks": 88.5},
    {"name": "Aarav", "roll": 250000101035, "marks": 76.0},
]


def main():
    workdir = tempfile.mkdtemp(prefix="q18_")
    try:
        path = os.path.join(workdir, "details.txt")
        with open(path, "w", encoding="utf-8") as handle:
            for student in STUDENTS:
                handle.write("Name: {}, Roll: {}, Marks: {}\n".format(
                    student["name"], student["roll"], student["marks"]))
        with open(path, "r", encoding="utf-8") as handle:
            print(handle.read())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
