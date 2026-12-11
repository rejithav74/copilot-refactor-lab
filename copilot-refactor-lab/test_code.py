import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([4, -1, 4, 0, -1], [-1, -1, 0, 4, 4]),
    ],
)
def test_bubble_sort_sorts_in_place(values, expected):
    result = bubble_sort(values)

    assert result == expected
    assert result is values


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([-2, 0, 3], 13),
        ([], 0),
        ((number for number in [1, -2, 3]), 14),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected