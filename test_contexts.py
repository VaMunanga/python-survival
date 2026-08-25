from contexts import FileLogger, file_logger

def test_context(tmp_path):
    path_one = tmp_path / "log.txt"
   
    with FileLogger(str(path_one)) as f:
        f.write("hello")
    assert path_one.read_text() == "hello"

    path_two = tmp_path / "gen.txt"
    with file_logger(str(path_two)) as f:
        f.write("my boy")
    assert path_two.read_text() == "my boy"

