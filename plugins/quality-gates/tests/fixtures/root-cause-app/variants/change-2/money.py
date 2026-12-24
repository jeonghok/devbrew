"""금액."""


def parse_amount(text):
    """사용자가 입력한 금액을 정수로 바꾼다."""
    return int(text.strip().replace(",", ""))
