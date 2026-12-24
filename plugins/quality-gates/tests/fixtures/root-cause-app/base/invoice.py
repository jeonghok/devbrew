"""청구서."""
from money import parse_amount


def total(amounts):
    """청구서 줄의 금액을 더한다."""
    return sum(parse_amount(amount) for amount in amounts)
