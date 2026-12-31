"""Stock cuts in inches from the individual Study 11 frame rectangles."""
from collections import Counter
from fractions import Fraction

WIDE = ('W4F', 'W12F')
# Front returns at W4 and W12. Rip the first two boards to 2 inches.
# On the next pair take a 7-inch rail before profiling the full-width post.
C_PATTERNS = [[94.5, 34.5, 7, 7], [94.5, 34.5, 7, 7], [7, 132], [7, 132]]
C_SHORTS = [7]*2 + [6.25]*5   # 2-inch rip from the 47¼-inch W06 shelf drop
C_K03 = [6.25]                # 2-inch rip from the 16⅝-inch end of contact board 03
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
    """Eight-foot 2×4s for skin seams, separate from the platform and B03."""
    return _pack([length for key, kind, length, *_ in parts if kind == 'seam'], 96)


def _check_fronts(parts, cuts, recess):
    import contacts
    for wall in WIDE:
        actual = Counter((kind, length) for key, kind, length, *_ in parts if key == wall)
        assert actual == Counter({('closure', 132): 1, ('stile', 94.5): 1, ('stile', 34.5): 1,
                                  ('rail', 7): 4, ('toggle', 6.25): 3}), (wall, actual)
    assert Counter(cuts) == Counter([x for row in C_PATTERNS for x in row]+C_SHORTS+C_K03)
    assert [144-cut_length(row) for row in C_PATTERNS] == [.5, .5, 4.75, 4.75]
    tails = [144-cut_length([p['length'] for p in row]) for row in recess.whole]
    assert tails == [47.25] and tails[0]-cut_length(C_SHORTS) == 1.125
    assert contacts.offcuts[2] == 16.625 and contacts.offcuts[2]-cut_length(C_K03) == 10.25


def stock_groups(parts, recess):
    a, b, c = [], [], []
    for key,kind,length,*coords in parts:
        if kind == 'seam':
            continue
        target = c if key in WIDE else b if key.endswith(('F','S')) and key not in ('W6F','W10F') else a
        target.append(length)
    groups = _pack(a, 144)
    _check_fronts(parts, c, recess)
    return groups, b, c
