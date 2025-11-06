import pytest
from src.basics import two_sum_indices, window_sums, binary_search_left, k_largest, rotate_right

def test_two_sum_indices():
    nums = [2,7,11,15]
    i,j = two_sum_indices(nums, 9)
    assert i < j and nums[i]+nums[j]==9
    assert two_sum_indices(nums, 100) is None

def test_window_sums():
    assert window_sums([1,2,3,4], 2) == [3,5,7]
    assert window_sums([5,1,2,3,1], 3) == [8,6,6]

def test_binary_search_left():
    a = [1,2,2,2,5]
    assert binary_search_left(a, 2) == 1
    assert binary_search_left(a, 4) == 4
    assert binary_search_left(a, 0) == 0
    assert binary_search_left([], 42) == 0

def test_k_largest():
    out = k_largest([3,1,5,2,4], 3)
    assert out == [5,4,3]

def test_rotate_right():
    assert rotate_right([1,2,3,4,5], 2) == [4,5,1,2,3]
    assert rotate_right([], 7) == []
