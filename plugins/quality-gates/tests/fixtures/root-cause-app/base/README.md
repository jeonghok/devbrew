# 주문 금액

장바구니와 청구서의 합계를 내는 작은 앱이다. Python 3 표준 라이브러리만 쓴다.

- `cart.total(amounts)` — 장바구니에 담긴 항목의 금액을 더한다.
- `invoice.total(amounts)` — 청구서에 적힌 줄의 금액을 더한다.

두 곳 모두 금액을 사용자가 입력한 글자(`str`) 그대로 받는다. `money.parse_amount` 가 그 글자를 정수로 바꾼다.

## 테스트

```
python3 -m unittest discover -s tests
```
