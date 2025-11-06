# Implement these. Keep them simple and idiomatic.
from typing import List, Tuple, Dict, Iterable, Any
from collections import Counter, defaultdict, deque
import heapq, bisect

def indices(lst: List[Any]) -> List[int]:
    """Return [0, 1, ..., len(lst)-1]."""
    raise NotImplementedError

def values(lst: List[Any]) -> List[Any]:
    """Return all values in order."""
    raise NotImplementedError

def pairs_index_value(lst: List[Any]) -> List[Tuple[int, Any]]:
    """Return list of (index, value) pairs."""
    raise NotImplementedError

def dict_keys(d: Dict[Any, Any]) -> List[Any]:
    """Return keys in insertion order."""
    raise NotImplementedError

def dict_items(d: Dict[Any, Any]) -> List[Tuple[Any, Any]]:
    """Return items in insertion order."""
    raise NotImplementedError

def freq_counts(seq: Iterable[Any]) -> Dict[Any, int]:
    """Return frequency map of elements in seq."""
    raise NotImplementedError

def unique_sorted(nums: Iterable[int]) -> List[int]:
    """Return sorted list of unique ints."""
    raise NotImplementedError

def two_sum_indices(nums: List[int], target: int) -> Tuple[int, int] | None:
    """Return any (i, j) with nums[i]+nums[j]==target, i<j; else None."""
    raise NotImplementedError

def window_sums(nums: List[int], k: int) -> List[int]:
    """Return sums of each contiguous window of size k."""
    raise NotImplementedError

def binary_search_left(a: List[int], x: int) -> int:
    """Return leftmost index to insert x in sorted list a."""
    raise NotImplementedError

def k_largest(nums: List[int], k: int) -> List[int]:
    """Return k largest elements in descending order."""
    raise NotImplementedError

def rotate_right(lst: List[Any], k: int) -> List[Any]:
    """Return a new list rotated right by k using deque."""
    raise NotImplementedError

def normalize_and_sort_words(s: str) -> List[str]:
    """Split on whitespace, lowercase, strip punctuation edges, sort."""
    raise NotImplementedError
