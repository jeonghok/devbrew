"""장바구니."""
from money import parse_amount


def total(amounts):
    """담긴 항목의 금액을 더한다."""
    return sum(parse_amount(amount.replace(",", "")) for amount in amounts)
