"""시즌 글(예: '6~11월', '연중 (6~10월 최적)', '10월 중순~5월 중순')을 달 목록으로"""
import re


def season_months(t):
    t = t or ''
    if t.startswith('연중'):
        return set(range(1, 13))
    out = set()
    for a, b in re.findall(r'(\d{1,2})~(\d{1,2})월', t):
        a, b = int(a), int(b)
        m = a
        while True:
            out.add(m)
            if m == b:
                break
            m = m % 12 + 1
    if not out:
        for a in re.findall(r'(\d{1,2})월', t):
            out.add(int(a))
    return out
