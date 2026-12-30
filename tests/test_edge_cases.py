import pytest

from splitter import split_equal


def test_shares_add_up_to_total():
    shares = split_equal(100, ["Asha", "Ravi", "Meena"])
    assert round(sum(shares.values()), 2) == 100
    assert shares == {"Asha": 33.34, "Ravi": 33.33, "Meena": 33.33}


@pytest.mark.parametrize("total, people", [(100, []), (100, ["Asha", "Asha"]), (-5, ["Asha"])])
def test_bad_input_is_rejected(total, people):
    with pytest.raises(ValueError):
        split_equal(total, people)
