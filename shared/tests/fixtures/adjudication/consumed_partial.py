def emit(report):
    # `held` 만 읽는다 — 일부만 읽는 소비자를 판정기가 잡는지 보는 재료
    return "held=%d" % report["counts"]["held"]
