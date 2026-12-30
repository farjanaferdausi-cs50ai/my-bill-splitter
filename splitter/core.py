"""Core logic for splitting shared expenses."""
from collections import defaultdict


def split_equal(total, people):
    """Split total equally. The shares always add up to the total, to the cent."""
    if not people:
        raise ValueError("Add at least one person to split the bill.")
    if len(set(people)) != len(people):
        raise ValueError("Each name can appear only once.")
    if total < 0:
        raise ValueError("The total cannot be negative.")
    cents = round(total * 100)
    base, extra = divmod(cents, len(people))
    return {person: (base + (i < extra)) / 100 for i, person in enumerate(people)}


def balances(expenses):
    """expenses: list of dicts like {"paid_by": "Asha", "amount": 900, "split_between": ["Asha", "Ravi"]}"""
    balance = defaultdict(float)
    for expense in expenses:
        shares = split_equal(expense["amount"], expense["split_between"])
        balance[expense["paid_by"]] += expense["amount"]
        for person, share in shares.items():
            balance[person] -= share
    return {person: round(amount, 2) for person, amount in balance.items()}


def settle_up(expenses):
    bal = balances(expenses)
    owes = sorted([(p, -a) for p, a in bal.items() if a < 0], key=lambda x: -x[1])
    gets = sorted([(p, a) for p, a in bal.items() if a > 0], key=lambda x: -x[1])

    payments = []
    i = j = 0
    while i < len(owes) and j < len(gets):
        debtor, debt = owes[i]
        creditor, credit = gets[j]
        amount = round(min(debt, credit), 2)
        payments.append((debtor, creditor, amount))
        owes[i] = (debtor, debt - amount)
        gets[j] = (creditor, credit - amount)
        if owes[i][1] < 0.01:
            i += 1
        if gets[j][1] < 0.01:
            j += 1
    return payments


def split_by_percentage(total, percentages):
    """Split a total amount by given percentages.

    Args:
        total (float or int): The total amount to split.
        percentages (dict): Mapping of person name to percentage (e.g., {'Asha': 50, 'Ravi': 30, 'Meena': 20}).

    Returns:
        dict: Mapping of person name to amount they owe, rounded to 2 decimal places.
    """
    if not percentages or any(pct < 0 for pct in percentages.values()):
        raise ValueError("Give each person a percentage of zero or more.")
    if abs(sum(percentages.values()) - 100) > 0.01:
        raise ValueError("Percentages must add up to 100.")
    # Calculate each share based on percentage
    shares = {person: round(total * pct / 100, 2) for person, pct in percentages.items()}
    # Adjust for any rounding discrepancy so that the sum matches the total
    discrepancy = round(total - sum(shares.values()), 2)
    if discrepancy != 0 and shares:
        # Add the discrepancy to the first person in the dict
        first_person = next(iter(shares))
        shares[first_person] = round(shares[first_person] + discrepancy, 2)
    return shares
