from pathlib import Path

import pytest

from sunflower.fibonacci import fibonacci
from sunflower.maker import make_sunflower


def test_sunflower_matches_expected():
    expected = Path("tests/data/sunflower-expected.svg").read_text()

    assert make_sunflower(0) == expected


@pytest.mark.parametrize(
    "n,expected",
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 3),
        (5, 5),
        (6, 8),
        (7, 13),
        (10, 55),
        (30, 832040),
    ],
)
def test_fibonacci_integer(n, expected):
    assert fibonacci(n) == pytest.approx(expected)


@pytest.mark.parametrize(
    "x,expected",
    [
        (-1.5, 0.217287),
        (-0.5, 0.351578),
        (0.0, 0.000000),
        (0.5, 0.568864),
        (2.0, 1.000000),
        (2.5, 1.489307),
    ],
)
def test_fibonacci_float(x, expected):
    assert fibonacci(x) == pytest.approx(expected, abs=1e-5)
