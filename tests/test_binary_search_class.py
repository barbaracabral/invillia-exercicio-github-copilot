# ...existing code...
import pytest
from binary_search.binary_search import BinarySearch

def test_search_found():
    bs = BinarySearch(sorted([5, 2, 8, 1, 9]))
    assert bs.search(1) == 0
    assert bs.search(8) == 3
    assert bs.search(9) == 4

def test_search_not_found():
    bs = BinarySearch(sorted([5, 2, 8, 1, 9]))
    assert bs.search(7) == -1

def test_empty_list():
    bs = BinarySearch([])
    assert bs.search(1) == -1

def test_single_element():
    bs = BinarySearch([42])
    assert bs.search(42) == 0
    assert bs.search(0) == -1

def test_duplicates_returns_valid_index():
    bs = BinarySearch(sorted([1, 2, 2, 2, 3]))
    idx = bs.search(2)
    assert idx in (1, 2, 3)
# ...existing code...