import pytest
import project

with open ("wordlist.txt", "r") as file:
    lines = file.readlines()

def test_validate_word1():
    assert project.validate_word("woozy", lines) == True
    assert project.validate_word("aaaaa", lines) == False
    assert project.validate_word("woozy", lines) == True
    assert project.validate_word("woozy", lines) == True

def test_validate_word_length():
    assert project.validate_word_length("aaaaa") == True
    assert project.validate_word_length("aaaa") == False
    assert project.validate_word_length("aaaaaa") == False
    assert project.validate_word_length("hdsiy") == True




#   🟨 ⬜ 🟩


def test_guess_results1():
    assert project.guess_results("woozy", "woozy") == "🟩🟩🟩🟩🟩"


def test_guess_results2():
    assert project.guess_results("puppy", "apple") == "🟨⬜🟩⬜⬜"


def test_guess_results3():
    assert project.guess_results("crazy", "maybe") == "⬜⬜🟨⬜🟨"

def test_guess_results4():
    assert project.guess_results("bbigg", "bingo") == "🟩⬜🟨🟩⬜"

def test_guess_results5():
    assert project.guess_results("aaaxx", "xxaaz") == "🟨⬜🟩🟨🟨"

def test_guess_results6():
    assert project.guess_results("ghost", "apple") == "⬜⬜⬜⬜⬜"

def test_guess_results7():
    assert project.guess_results("madam", "dream") == "⬜⬜🟨🟩🟩"

def test_guess_results8():
    assert project.guess_results("eerie", "water") == "🟨⬜🟨⬜⬜"

def test_guess_results9():
    assert project.guess_results("stops", "spots") == "🟩🟨🟩🟨🟩"
