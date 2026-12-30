import pytest

from splitter import split_by_percentage


def test_percentage_split():
    assert split_by_percentage(200, {"Asha": 50, "Ravi": 30, "Meena": 20}) == {"Asha": 100.0, "Ravi": 60.0, "Meena": 40.0}


def test_percentage_split_keeps_every_cent():
    shares = split_by_percentage(100, {"Asha": 33.33, "Ravi": 33.33, "Meena": 33.34})
    assert round(sum(shares.values()), 2) == 100


@pytest.mark.parametrize("percentages", [{}, {"Asha": 60}, {"Asha": 150, "Ravi": -50}])
def test_bad_percentages_are_rejected(percentages):
    with pytest.raises(ValueError):
        split_by_percentage(100, percentages)
