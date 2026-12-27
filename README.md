# bill-splitter

Split shared bills between friends and work out who pays whom.

## Core Functions

The `splitter/core.py` module provides three main functions to help you calculate how to split expenses among a group of people.

### `split_equal(total, people)`

- **Purpose**: Split a total amount equally among a list of people.
- **Parameters**:
  - `total` (float or int): The total amount to be split.
  - `people` (list of str): A list of names (or identifiers) representing the participants.
- **Returns**: A dictionary mapping each person to their share, rounded to two decimal places.

**Example**:
```python
from splitter.core import split_equal

people = ["Asha", "Ravi", "Mira"]
shares = split_equal(120, people)
print(shares)  # {'Asha': 40.0, 'Ravi': 40.0, 'Mira': 40.0}
```

### `balances(expenses)`

- **Purpose**: Compute the net balance for each participant based on a list of expenses.
- **Parameters**:
  - `expenses` (list of dict): Each expense dictionary should contain:
    - `"paid_by"` (str): Who paid the expense.
    - `"amount"` (float or int): The amount paid.
    - `"split_between"` (list of str): Who the expense should be split among.
- **Returns**: A dictionary where each key is a participant and the value is the net amount they owe (negative) or are owed (positive), rounded to two decimal places.

**Example**:
```python
from splitter.core import balances

expenses = [
    {"paid_by": "Asha", "amount": 90, "split_between": ["Asha", "Ravi"]},
    {"paid_by": "Ravi", "amount": 60, "split_between": ["Asha", "Ravi", "Mira"]},
]
print(balances(expenses))
# Output might be: {'Asha': -15.0, 'Ravi': 15.0, 'Mira': 0.0}
```

### `settle_up(expenses)`

- **Purpose**: Generate a list of payments that will settle all balances, minimizing the number of transactions.
- **Parameters**:
  - `expenses` (list of dict): Same format as required by `balances`.
- **Returns**: A list of tuples `(debtor, creditor, amount)` indicating who should pay whom and how much.

**Example**:
```python
from splitter.core import settle_up

expenses = [
    {"paid_by": "Asha", "amount": 90, "split_between": ["Asha", "Ravi"]},
    {"paid_by": "Ravi", "amount": 60, "split_between": ["Asha", "Ravi", "Mira"]},
]
payments = settle_up(expenses)
for debtor, creditor, amount in payments:
    print(f"{debtor} pays {creditor}: ${amount}")
# Possible output:
# Ravi pays Asha: $15.0
```

These utilities make it straightforward to track shared expenses and determine the minimal set of transactions required to settle up.
