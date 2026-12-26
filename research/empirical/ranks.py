"""Spearman rank correlation with tied values handled. Standard library only."""
import math

def avg_rank(values):
    """Ranks from 1. Tied values share the mean of the ranks they cover."""
    values = [float(v) for v in values]
    order = sorted(range(len(values)), key=values.__getitem__)
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for k in range(i, j + 1):
            ranks[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return ranks

def spearman(x, y):
    """Pearson correlation of the average ranks. NaN if either side is constant."""
    rx, ry = avg_rank(x), avg_rank(y)
    if len(rx) != len(ry):
        raise ValueError('x and y have different lengths')
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    sxy = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    sxx, syy = sum((a - mx) ** 2 for a in rx), sum((b - my) ** 2 for b in ry)
    return sxy / math.sqrt(sxx * syy) if sxx and syy else math.nan
