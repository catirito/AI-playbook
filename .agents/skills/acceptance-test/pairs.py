"""Compare non-empty, unordered (identity, value) samples at an output boundary."""
from collections import Counter


def verify_pairs(expected, observed):
    """Supply hashable pairs from an independent fixture and the decoded artifact."""
    wanted = Counter(expected)
    if not wanted:
        raise AssertionError("An identity check needs a non-empty reference sample")
    if Counter(observed) != wanted:
        raise AssertionError("Identity, associated value or multiplicity changed")
