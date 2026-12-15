import pytest

import assignment


@pytest.fixture(autouse=True)
def empty_folder(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


def make_file(name, text):
    file = open(name, "w")
    file.write(text)
    file.close()


def read_file(name):
    file = open(name, "r")
    text = file.read()
    file.close()
    return text


def test_ex1_count_above():
    make_file("numbers.txt", "12\n7\n30\n45\n9\n")
    assert assignment.CountAbove("numbers.txt", 10) == 3
    assert assignment.CountAbove("numbers.txt", 40) == 1


def test_ex1_equal_not_counted():
    make_file("numbers.txt", "10\n20\n10\n21")
    assert assignment.CountAbove("numbers.txt", 10) == 2
    assert assignment.CountAbove("numbers.txt", 21) == 0


def test_ex1_all_or_none():
    make_file("marks.txt", "-5\n0\n3\n")
    assert assignment.CountAbove("marks.txt", -10) == 3
    assert assignment.CountAbove("marks.txt", 100) == 0
    assert assignment.CountAbove("marks.txt", -1) == 2


def test_ex2_table_of_7():
    assignment.SaveTable("table.txt", 7)
    expected = ""
    for x in range(1, 11):
        expected = expected + "7 x " + str(x) + " = " + str(7 * x) + "\n"
    assert read_file("table.txt") == expected


def test_ex2_first_and_last_line():
    assignment.SaveTable("twelve.txt", 12)
    lines = read_file("twelve.txt").split("\n")
    assert lines[0] == "12 x 1 = 12"
    assert lines[9] == "12 x 10 = 120"
    assert len(read_file("twelve.txt").strip().split("\n")) == 10


def test_ex2_replaces_old_file():
    make_file("table.txt", "old line\nold line\n")
    assignment.SaveTable("table.txt", 2)
    text = read_file("table.txt")
    assert "old" not in text
    assert text.startswith("2 x 1 = 2\n")
    assert text.endswith("2 x 10 = 20\n")


def test_ex3_returns_count():
    make_file("results.txt", "Anu,85\nBat,42\nTom,67\nSaraa,30\n")
    assert assignment.SavePassed("results.txt", "passed.txt") == 2


def test_ex3_writes_names():
    make_file("results.txt", "Anu,85\nBat,42\nTom,67\nSaraa,30\nNomin,50")
    assignment.SavePassed("results.txt", "passed.txt")
    assert read_file("passed.txt") == "Anu\nTom\nNomin\n"


def test_ex3_nobody_passed():
    make_file("results.txt", "Bat,42\nSaraa,30\n")
    assert assignment.SavePassed("results.txt", "passed.txt") == 0
    assert read_file("passed.txt") == ""


def test_ex3_replaces_old_file():
    make_file("passed.txt", "Old\nNames\n")
    make_file("results.txt", "Bold,99\n")
    assert assignment.SavePassed("results.txt", "passed.txt") == 1
    assert read_file("passed.txt") == "Bold\n"
