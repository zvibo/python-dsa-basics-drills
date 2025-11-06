import pytest
from src.basics import freq_counts, unique_sorted

def test_freq_counts():
    s = "mississippi"
    out = freq_counts(s)
    assert out['s'] == 4 and out['i'] == 4 and out['m'] == 1 and out['p'] == 2

def test_unique_sorted():
    assert unique_sorted([3,1,2,3,2,1]) == [1,2,3]
    assert unique_sorted([]) == []
