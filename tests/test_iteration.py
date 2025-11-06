import pytest
from src.basics import indices, values, pairs_index_value, dict_keys, dict_items

def test_indices_basic():
    assert indices([10,20,30]) == [0,1,2]
    assert indices([]) == []

def test_values_basic():
    assert values([3,1,4]) == [3,1,4]

def test_pairs_index_value():
    assert pairs_index_value(['a','b']) == [(0,'a'),(1,'b')]

def test_dict_keys_items_order_preserved():
    d = {}
    d['x']=1; d['y']=2; d['z']=3
    assert dict_keys(d) == ['x','y','z']
    assert dict_items(d) == [('x',1),('y',2),('z',3)]
