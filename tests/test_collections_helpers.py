"""Comprehensive tests for collections_helpers (previously 0% coverage)."""

import pytest

from src.utils.collections_helpers import (
    chunk,
    deep_merge,
    flatten,
    frequency_count,
    group_by,
    invert_dict,
    partition,
    sliding_window,
    unique_preserve_order,
    zip_longest_custom,
)


class TestFlatten:
    def test_flat_list(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_nested_list(self):
        assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]

    def test_deeply_nested(self):
        assert flatten([[[1]], [[2]], [[3]]]) == [1, 2, 3]

    def test_empty(self):
        assert flatten([]) == []

    def test_mixed_types(self):
        assert flatten([1, ["a", "b"], [2.0]]) == [1, "a", "b", 2.0]


class TestChunk:
    def test_even_chunks(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_chunks(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_single_chunk(self):
        assert chunk([1, 2, 3], 5) == [[1, 2, 3]]

    def test_size_one(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_empty_list(self):
        assert chunk([], 3) == []

    def test_invalid_size(self):
        with pytest.raises(ValueError, match="chunk size must be positive"):
            chunk([1, 2], 0)

    def test_negative_size(self):
        with pytest.raises(ValueError):
            chunk([1], -1)


class TestUniquePreserveOrder:
    def test_with_duplicates(self):
        assert unique_preserve_order([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]

    def test_no_duplicates(self):
        assert unique_preserve_order([1, 2, 3]) == [1, 2, 3]

    def test_all_same(self):
        assert unique_preserve_order([5, 5, 5]) == [5]

    def test_empty(self):
        assert unique_preserve_order([]) == []

    def test_strings(self):
        assert unique_preserve_order(["a", "b", "a"]) == ["a", "b"]


class TestGroupBy:
    def test_group_by_length(self):
        result = group_by(["hi", "hey", "hello", "ok"], len)
        assert result == {2: ["hi", "ok"], 3: ["hey"], 5: ["hello"]}

    def test_group_by_parity(self):
        result = group_by([1, 2, 3, 4, 5], lambda x: x % 2)
        assert result == {1: [1, 3, 5], 0: [2, 4]}

    def test_empty(self):
        assert group_by([], lambda x: x) == {}


class TestDeepMerge:
    def test_simple_merge(self):
        assert deep_merge({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_nested_merge(self):
        d1 = {"a": {"x": 1, "y": 2}}
        d2 = {"a": {"y": 3, "z": 4}}
        assert deep_merge(d1, d2) == {"a": {"x": 1, "y": 3, "z": 4}}

    def test_overwrite_non_dict(self):
        assert deep_merge({"a": 1}, {"a": 2}) == {"a": 2}

    def test_dict_over_non_dict(self):
        assert deep_merge({"a": 1}, {"a": {"b": 2}}) == {"a": {"b": 2}}

    def test_empty_dicts(self):
        assert deep_merge({}, {}) == {}


class TestInvertDict:
    def test_basic(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    def test_empty(self):
        assert invert_dict({}) == {}


class TestSlidingWindow:
    def test_basic(self):
        assert sliding_window([1, 2, 3, 4, 5], 3) == [[1, 2, 3], [2, 3, 4], [3, 4, 5]]

    def test_window_equals_list(self):
        assert sliding_window([1, 2, 3], 3) == [[1, 2, 3]]

    def test_window_larger_than_list(self):
        assert sliding_window([1, 2], 5) == [[1, 2]]

    def test_window_size_one(self):
        assert sliding_window([1, 2, 3], 1) == [[1], [2], [3]]

    def test_empty_list(self):
        assert sliding_window([], 3) == []

    def test_invalid_size(self):
        with pytest.raises(ValueError):
            sliding_window([1, 2], 0)


class TestPartition:
    def test_basic(self):
        evens, odds = partition([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
        assert evens == [2, 4]
        assert odds == [1, 3, 5]

    def test_all_true(self):
        t, f = partition([2, 4, 6], lambda x: x % 2 == 0)
        assert t == [2, 4, 6]
        assert f == []

    def test_all_false(self):
        t, f = partition([1, 3, 5], lambda x: x % 2 == 0)
        assert t == []
        assert f == [1, 3, 5]

    def test_empty(self):
        t, f = partition([], lambda x: True)
        assert t == []
        assert f == []


class TestFrequencyCount:
    def test_basic(self):
        assert frequency_count([1, 2, 2, 3, 3, 3]) == {1: 1, 2: 2, 3: 3}

    def test_strings(self):
        assert frequency_count(["a", "b", "a"]) == {"a": 2, "b": 1}

    def test_empty(self):
        assert frequency_count([]) == {}


class TestZipLongestCustom:
    def test_equal_length(self):
        result = zip_longest_custom([1, 2], [3, 4])
        assert result == [(1, 3), (2, 4)]

    def test_unequal_length(self):
        result = zip_longest_custom([1, 2, 3], [4, 5], fillvalue=0)
        assert result == [(1, 4), (2, 5), (3, 0)]

    def test_empty_input(self):
        assert zip_longest_custom() == []

    def test_default_fillvalue(self):
        result = zip_longest_custom([1, 2, 3], [4])
        assert result == [(1, 4), (2, None), (3, None)]
