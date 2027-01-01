"""Stock cuts in inches from the individual Study 14 frame rectangles."""
from collections import Counter
from fractions import Fraction

WIDE = ('W4F', 'W12F')
# Two 2″ rips, two shared corner stiles and two full blanks for the profiled edge.
C_PATTERNS = [[94.5,34.5,6.25,6.25]]*2 + [[132]]*4
# D is ripped to 2¼″. The two short lower stiles come from existing drops.
DEEP = ('W6S', 'W10S')
D_PATTERNS = [[116.25,16,4.375,4.375]]*2
D_RECOVERY = [35.25]*2
# The 9¼″ and 9″ rails come from the four C02 ends. Recover the rest
# before ripping the W06 shelf drop and the mantel cap boards on W11.
A_RECOVERY = [9.25,9.25,9,9,7.5,7.5,7.5,6.25]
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
    # Leave board 15 full width for the pair of 2¼″-deep returns.
    # The 17¼″ section supplies two 1½″ strips, three blocks per strip.
    assert 25.75-cut_length([3.625,3.625,17.25])==.875
    assert cut_length([6.375,5.625,4.875])==17.25
    assert 2*(1.5+KERF)<=3.5 and 2.25+KERF<=3.5
    return wall

def narrow_patterns(b):
    # One bottom rail each for W4S and W12S from the two upper mantel rips.
    lengths=list(b)
    for _ in range(2):
        lengths.remove(5.625)
    bins=_pack(lengths,144)
    assert len(bins)==8
    return bins

def _wall_patterns(lengths):
    """Free the last 144″ board by sharing eight short cuts with C02, W06 and W11."""
    rows=_pack(lengths,144)
    # With the 9″ and 9¼″ rails off the four long boards, place four 6¼″
    # and two 7½″ pieces there. Three 2⅞″ parts fit the 46½″ triple runs.
    for row in [[130.5,9.25,2.875]]*2+[[130.5,9,2.875],[130.5,9]]+[[46.5]*3]*3+[[7.5]*5+[6.25]*5]:
        rows.remove(row)
    rows+=[[130.5,6.25,6.25]]*2+[[130.5,7.5]]*2+[[46.5]*3+[2.875]]*3
    assert len(rows)==101 and max(map(cut_length,rows))<=144
    assert Counter(sum(rows,[])+A_RECOVERY)==Counter(lengths)
    return rows

def _check_recovery(recess):
    import surround
    # Count the available cuts at their actual section, including each kerf.
    [shelf]=recess.whole
    assert 144-cut_length([p['length'] for p in shelf])==47.25
    caps=sorted(p['length'] for p in surround.parts if p['source']=='B')
    lips=sorted(p['length'] for p in surround.parts if p['source']=='C')
    assert caps==[98.5,122.25] and lips==[98.5]*2+[122.25]*2
    assert 144-cut_length([132,9.25])==2.5 and 144-cut_length([132,9])==2.75
    assert 47.25-cut_length([7.5,35.25])==4.25
    assert 144-cut_length([98.5,7.5,35.25])==2.375
    assert 144-cut_length([122.25,7.5,6.25])==7.625
    assert 144-cut_length([98.5,5.625]+[2]*9)==20.5
    assert 2.25+KERF<=3.5 and 2*(1.5+KERF)<=3.5

def stock_groups(parts, recess):
    import contacts
    contacts.check_frames(parts)
    _check_recovery(recess)
    a,b,c,d=[],[],[],[]
    for key,kind,length,*coords in parts:
        if kind=='seam':
            continue
        target = d if key in DEEP else c if key in WIDE else b if key.endswith(('F','S')) and key not in ('W6F','W10F') else a
        target.append(length)
    assert Counter(c)==Counter(x for row in C_PATTERNS for x in row)
    assert [144-cut_length(row) for row in C_PATTERNS]==[2,2,11.875,11.875,11.875,11.875]
    assert Counter(d)==Counter(sum(D_PATTERNS,[])+D_RECOVERY)
    assert all(144-cut_length(row)==2.5 for row in D_PATTERNS)
    return _wall_patterns(a),b,c
