import pytest
from src.basics import normalize_and_sort_words

def test_normalize_and_sort_words():
    s = "  Hello, world! hello...  WORLD? "
    assert normalize_and_sort_words(s) == ['hello','hello','world','world']
