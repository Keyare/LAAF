"""Stock cuts in inches from the individual Study 12 frame rectangles."""
from collections import Counter
from fractions import Fraction

WIDE = ('W4F', 'W12F')
# Two 2″ rips, two shared corner stiles and two full blanks for the profiled edge.
C_PATTERNS = [[94.5,34.5,6.25,6.25]]*2 + [[132]]*4
KERF = Fraction(1, 8)


def cut_length(row):
    return sum(row) + len(row) * KERF


def _pack(lengths, stock):
    """Compare repeatable cutting orders, using exact sixteenths including kerf.

    Try longest first, and group similar lengths by demand to repeat patterns.
    Select the fewest boards found, then favour trim allowance and fewer setups.
    """
    cuts = [Fraction(v) for v in lengths]
    if not cuts:
        return []
    assert all(0 < x <= stock - KERF and (16*x).denominator == 1 for x in cuts)
    widths = Counter(int(16*(x+KERF)) for x in cuts)
    orders = {tuple(sorted(widths, reverse=True))}
    for inches in (1, 4, 8, 12, 24):
        for sign in (-1, 1):
            orders.add(tuple(sorted(widths, key=lambda x: (x//(16*inches), sign*widths[x], x), reverse=True)))

    best = None
    for order in sorted(orders):
        for allowance in (2, 0):  # ⅛ inch of optional trim beyond the last kerf
            limit = 16*stock - allowance
            if max(widths) > limit:
                continue
            for best_fit in (False, True):
                rows, free = [], []
                for length in order:
                    for _ in range(widths[length]):
                        fits = (i for i, room in enumerate(free) if room >= length)
                        i = min(fits, key=free.__getitem__, default=len(rows)) if best_fit else next(fits, len(rows))
                        if i == len(rows):
                            rows.append([])
                            free.append(limit)
                        rows[i].append(length)
                        free[i] -= length
                layout = tuple(sorted((tuple(sorted(row, reverse=True)) for row in rows), reverse=True))
                score = (len(rows), -allowance, len(set(layout)), -max(free), layout)
                if best is None or score < best:
                    best = score
    assert best, 'No valid cutting pattern for this stock.'
    boards = [[Fraction(x, 16)-KERF for x in row] for row in best[-1]]
    assert Counter(cuts) == Counter(x for row in boards for x in row)
    assert max(map(cut_length, boards)) <= stock
    return boards


def seam_patterns(parts):
    """Full depth rails first. Recover pillar seam pieces from boards 08 and 15."""
    wall = _pack([v for k,t,v,*_ in parts if t=='seam' and not k.endswith(('F','S'))],96)
    assert len(wall)==6 and 96-cut_length(wall[-1])==25.75
    expected={'W2F':6.375,'W2S':5.625,'W4F':6.25,'W4S':4.875,'W6F':6.375,'W6S':3.625}
    expected.update({'W'+str(16-int(k[1]))+k[-1]:v for k,v in list(expected.items())})
    cuts=[(k,v) for k,t,v,*_ in parts if k.endswith(('F','S')) and t=='seam']
    assert len(cuts)==12 and dict(cuts)==expected
    assert 96-8*(8.25+KERF)==29 and 29-cut_length([6.375]*2+[6.25]*2)==3.25
    assert 25.75-21-KERF==4.625 and cut_length([6.375,5.625,4.875,3.625])==21
    assert 2*(1.5+KERF)<=3.5
    return wall

def narrow_patterns(b):
    # Rip the 47¼″ W06 shelf drop to yield the two short rear stile pieces.
    lengths=list(b)
    for _ in range(2):
        lengths.remove(35.25)
    bins=_pack(lengths,144)
    assert 47.25-cut_length([35.25])==11.875
    assert len(bins)==10
    return bins

def stock_groups(parts, recess):
    import contacts
    contacts.check_frames(parts)
    a,b,c=[],[],[]
    for key,kind,length,*coords in parts:
        if kind=='seam':
            continue
        target = c if key in WIDE else b if key.endswith(('F','S')) and key not in ('W6F','W10F') else a
        target.append(length)
    assert Counter(c)==Counter(x for row in C_PATTERNS for x in row)
    assert [144-cut_length(row) for row in C_PATTERNS]==[2,2,11.875,11.875,11.875,11.875]
    return _pack(a,144),b,c
