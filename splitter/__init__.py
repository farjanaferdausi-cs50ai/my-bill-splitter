"""bill-splitter: split shared bills and settle up."""
from .core import split_equal, balances, settle_up, split_by_percentage

__all__ = ["split_equal", "balances", "settle_up", "split_by_percentage"]
__version__ = "0.2.0"
