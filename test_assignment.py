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


def test_ex1_highest_score():
    make_file("scores.txt", "Anu,85\nBat,42\nTom,91\nSaraa,67\n")
    assert assignment.HighestScore("scores.txt") == "Tom"


def test_ex1_first_and_last_line():
    make_file("first.txt", "Nomin,99\nBold,20\nZaya,98")
    assert assignment.HighestScore("first.txt") == "Nomin"
    make_file("last.txt", "Bold,20\nZaya,9\nAnu,100\n")
    assert assignment.HighestScore("last.txt") == "Anu"


def test_ex1_tie_and_numbers():
    make_file("tie.txt", "Bat,70\nTom,80\nAnu,80\n")
    assert assignment.HighestScore("tie.txt") == "Tom"
    make_file("numbers.txt", "Anu,9\nBat,10\n")
    assert assignment.HighestScore("numbers.txt") == "Bat"
    make_file("one.txt", "Saraa,55\n")
    assert assignment.HighestScore("one.txt") == "Saraa"


def test_ex2_keeps_old_lines():
    make_file("scores.txt", "Anu,85\nBat,42\n")
    assignment.AddScore("scores.txt", "Tom", 67)
    assert read_file("scores.txt") == "Anu,85\nBat,42\nTom,67\n"
    assignment.AddScore("scores.txt", "Saraa", 90)
    assert read_file("scores.txt") == "Anu,85\nBat,42\nTom,67\nSaraa,90\n"


def test_ex2_returns_number_of_lines():
    make_file("scores.txt", "Anu,85\nBat,42\nTom,67\n")
    assert assignment.AddScore("scores.txt", "Saraa", 90) == 4
    assert assignment.AddScore("scores.txt", "Bold", 5) == 5


def test_ex2_new_file():
    assert assignment.AddScore("new.txt", "Anu", 85) == 1
    assert read_file("new.txt") == "Anu,85\n"
