from cintext_managers import FileLogger, file_logger

def test_context(tmp_path):
    path = tmp_path / "log.txt"

    FileLogger(path)
    with FileLogger(str(path)) as f:
        f.write("hello")
    assert path.read_text() == "hello"

    with file_logger(str(path)) as f:
        f.write("my boy")
    assert path.read_text() == "my boy"

    