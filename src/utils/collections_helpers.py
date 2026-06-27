"""Collection manipulation utilities."""

from typing import Any, Callable, Dict, List, Optional, TypeVar

T = TypeVar("T")


def flatten(nested: List) -> List:
    """Flatten a nested list structure into a single list."""
    result: List = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(lst: List[T], size: int) -> List[List[T]]:
    """Split a list into chunks of a given size."""
    if size <= 0:
        raise ValueError("chunk size must be positive")
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def unique_preserve_order(lst: List[T]) -> List[T]:
    """Remove duplicates while preserving insertion order."""
    seen: set = set()
    result: List[T] = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def group_by(lst: List[T], key_func: Callable[[T], Any]) -> Dict[Any, List[T]]:
    """Group elements of a list by a key function."""
    groups: Dict[Any, List[T]] = {}
    for item in lst:
        key = key_func(item)
        if key not in groups:
            groups[key] = []
        groups[key].append(item)
    return groups


def deep_merge(dict1: Dict, dict2: Dict) -> Dict:
    """Deep merge two dictionaries. Values from dict2 take precedence."""
    result = dict1.copy()
    for key, value in dict2.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def invert_dict(d: Dict) -> Dict:
    """Invert a dictionary (swap keys and values)."""
    return {v: k for k, v in d.items()}


def sliding_window(lst: List[T], window_size: int) -> List[List[T]]:
    """Generate sliding windows over a list."""
    if window_size <= 0:
        raise ValueError("window_size must be positive")
    if window_size > len(lst):
        return [lst[:]] if lst else []
    return [lst[i : i + window_size] for i in range(len(lst) - window_size + 1)]


def partition(
    lst: List[T], predicate: Callable[[T], bool]
) -> tuple[List[T], List[T]]:
    """Split a list into two based on a predicate (true_items, false_items)."""
    true_items: List[T] = []
    false_items: List[T] = []
    for item in lst:
        if predicate(item):
            true_items.append(item)
        else:
            false_items.append(item)
    return true_items, false_items


def frequency_count(lst: List) -> Dict[Any, int]:
    """Count the frequency of each element in a list."""
    counts: Dict[Any, int] = {}
    for item in lst:
        counts[item] = counts.get(item, 0) + 1
    return counts


def zip_longest_custom(
    *iterables: List, fillvalue: Any = None
) -> List[tuple]:
    """Zip iterables together, filling shorter ones with a fill value."""
    max_len = max(len(it) for it in iterables) if iterables else 0
    result: List[tuple] = []
    for i in range(max_len):
        row = tuple(it[i] if i < len(it) else fillvalue for it in iterables)
        result.append(row)
    return result
