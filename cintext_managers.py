from contextlib import contextmanager

class FileLogger:
    def __init__(self, filename: str):
        self.filename = filename

    def __enter__(self):
        self.file = open(self.filename, "a")
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()

#generator based context manager

@contextmanager
def file_logger(filename: str):
    f = open(filename, "a")
    try:
        yield f
    finally:
        f.close()

with file_logger("log.txt") as f:
    f.write("Generator-based context manager works\n")

with FileLogger("log.txt") as f:
    f.write("Class-based context manager works\n")

with open("log.txt", "r") as f:
    print(f.read())

