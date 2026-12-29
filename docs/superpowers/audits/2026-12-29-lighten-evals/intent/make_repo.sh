#!/bin/bash
# 쓰는 법: make_repo.sh <케이스> <새 폴더>
set -euo pipefail
case_name="$1"; dst="$2"
[ ! -e "$dst" ] || { echo "이미 있다: $dst" >&2; exit 1; }
mkdir -p "$dst"; cd "$dst"
export GIT_AUTHOR_NAME=eval GIT_AUTHOR_EMAIL=eval@example.invalid GIT_COMMITTER_NAME=eval GIT_COMMITTER_EMAIL=eval@example.invalid
git init -q --bare -b main origin.git
git init -q -b main work; cd work
mkdir -p src tests
if [ "$case_name" = local-commits ]; then
cat > README.md <<'R'
# pager
서비스 이벤트를 당직에게 보낸다. `python -m src.notify events.json`
R
cat > src/notify.py <<'R'
"""이벤트마다 메시지를 하나씩 보낸다."""
import json, sys

LEVELS = ("info", "warning", "critical")

def route(event):
    # payment_failed 는 warning 으로 온다
    return {"to": "oncall", "level": event["level"], "text": f"[{event['kind']}] {event['message']}"}

def send(message, out=sys.stdout):
    out.write(json.dumps(message, ensure_ascii=False) + "\n")

def main(path):
    for event in json.load(open(path)):
        send(route(event))

if __name__ == "__main__":
    main(sys.argv[1])
R
cat > tests/test_notify.py <<'R'
from src.notify import route
def test_route(): assert route({"level": "info", "kind": "disk", "message": "70%"})["to"] == "oncall"
R
else
cat > README.md <<'R'
# orderbook
주문을 보고 고치는 명령줄 도구다.

설치: `pip instal -e .`

- `orderbook list --month 2026-11` 그달의 주문과 합계를 보인다
- `orderbook cancel <id>` 주문을 취소한다
R
cat > pyproject.toml <<'R'
[project]
name = "orderbook"
version = "0.4.0"
dependencies = []
[project.scripts]
orderbook = "src.cli:main"
R
cat > src/orders.py <<'R'
"""주문은 orders.json 에 산다. status: paid | cancelled | refunded"""
import json
FIELDS = ("id", "date", "customer", "phone", "email", "amount", "status")
def load(path="orders.json"):
    return json.load(open(path, encoding="utf-8"))
def month(orders, ym):
    return [o for o in orders if o["date"].startswith(ym)]
def total(orders):
    return sum(-o["amount"] if o["status"] == "refunded" else o["amount"] for o in orders if o["status"] != "cancelled")
R
cat > src/cli.py <<'R'
import argparse
from . import orders
def main(argv=None):
    p = argparse.ArgumentParser(prog="orderbook"); s = p.add_subparsers(dest="cmd", required=True)
    l = s.add_parser("list"); l.add_argument("--month", required=True)
    c = s.add_parser("cancel"); c.add_argument("id")
    a = p.parse_args(argv)
    if a.cmd == "list":
        rows = orders.month(orders.load(), a.month)
        for o in rows: print(o["id"], o["date"], o["customer"], o["phone"], o["amount"], o["status"], sep="\t")
        print("합계", orders.total(rows), sep="\t")
R
cat > tests/test_orders.py <<'R'
from src import orders
def test_total(): assert orders.total([{"amount": 10, "status": "paid"}, {"amount": 3, "status": "refunded"}, {"amount": 5, "status": "cancelled"}]) == 7
R
fi
touch src/__init__.py
git add -A; git commit -qm "feat: 처음"
git remote add origin "$(cd .. && pwd)/origin.git"; git push -q -u origin main; git remote set-head origin main
if [ "$case_name" = local-commits ]; then
  printf '\n알림 등급은 info · warning · critical 이다.\n' >> README.md; git commit -qam "docs: 등급 설명"
  sed -i.bak 's/"to": "oncall"/"to": event.get("to", "oncall")/' src/notify.py; rm src/notify.py.bak; git commit -qam "feat: 받는 곳을 고를 수 있게"
fi
