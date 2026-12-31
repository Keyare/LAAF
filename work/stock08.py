"""Verified crosscut groups for Study 10, all dimensions in inches."""
from collections import Counter
from fractions import Fraction

# Each line starts with quantity. Allow one crosscut per piece.
A_PATTERNS = """6 94.5 34.5 13
4 78.5 55.75 9
4 94.5 23.0625 13 12.75
2 71 71
2 94.5 32 9 7.75
4 64.125 28.125 23.0625 23.0625
5 94.5 23.0625 23.0625
2 96.25 23.0625 23.0625
5 58.5 55.5 29.375
2 94.5 23.0625 18.375 6.625
1 55.5 55.5 32
6 94.5 30.5 18.375
2 64.125 44.25 23.0625 7.5
8 94.5 25.5 23.0625
4 94.5 34.5 7.75 6.625
2 94.5 23 18.375 7.5
6 94.5 27 21.875
3 94.5 34.5 14.5
3 94.5 34.5 14.25
6 94.5 34.5 14
4 77.25 23.0625 23.0625 15
6 78.5 55.5 9.25
1 65.25 32 23.0625 23.0625
1 29.375 23.25 23.25 22.5 19.75 14.125 10.25
2 94.5 44.25
2 78.5 64.125
1 73.5 65.25
1 73.25 65.25
1 65.25 55.5 15 7.5
1 55.5 55.5 23.0625 7.5
1 55.5 50.25 15 10.25 10.25
1 50.25 34.5 34.5 23.0625"""
WIDE = ('W4F', 'W12F')
C_PATTERNS = [[94.5,34.5,7.875,6.375] for _ in range(4)]
# Cut these six shorts from the 47¼ in. full-width W8 drop on W06.
C_SHORTS = [7.875]*4 + [6.375]*2

def cut_length(row):
    return sum(row) + len(row)*.125

def stock_groups(parts, recess):
    a, b, c = [], [], []
    for key,kind,length,*coords in parts:
        target = c if key in WIDE else b if key.endswith(('F','S')) else a
        target.append(length)
    groups = []
    for line in A_PATTERNS.splitlines():
        n, *values = line.split()
        groups.extend([[Fraction(x) for x in values] for _ in range(int(n))])
    assert Counter(a) == Counter(x for row in groups for x in row), 'Revise A patterns for the new flat geometry'
    assert len(groups)==99 and max(map(cut_length,groups))<=143.875
    assert Counter(c) == Counter([x for row in C_PATTERNS for x in row]+C_SHORTS), 'Revise C for W4F / W12F'
    assert max(map(cut_length,C_PATTERNS))<=144
    tails=[144-cut_length([part['length'] for part in row]) for row in recess.whole]
    assert tails==[47.25] and cut_length(C_SHORTS)==45 and min(tails)>=cut_length(C_SHORTS)
    return groups, b, c
