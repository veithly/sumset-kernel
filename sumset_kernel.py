"""Fixed-point pruning and exact decomposition of finite integer sumsets."""
from __future__ import annotations
from itertools import combinations
from typing import Iterable

def kernel(values: Iterable[int]) -> tuple[frozenset[int], frozenset[int]]:
    """Return mandatory normalized left elements and possible right elements.

    For a nontrivial decomposition, normalize both minima to zero and orient
    the smallest positive offset to the left. Singletons are not factors here.

    >>> kernel([9, 11, 13, 15])
    (frozenset({0, 2}), frozenset({0, 2, 4}))
    """
    raw = frozenset(values)
    if not raw:
        return frozenset(), frozenset()
    base = min(raw)
    s = frozenset(x-base for x in raw)
    if len(s) == 1:
        return s, s
    first = min(s-{0})
    forced = {0, first}
    possible = {b for b in s if b+first in s}
    while len(possible)>1:
        new = {z for z in s if z not in forced and
               not any(z-b in s for b in possible if b)}
        if not new:
            break
        forced.update(new)
        possible = {b for b in possible if all(a+b in s for a in new)}
    return frozenset(forced), frozenset(possible)

def decomposition(values: Iterable[int]) -> tuple[tuple[int, ...], tuple[int, ...]] | None:
    """Return factors with at least two elements each, or None if impossible.

    >>> decomposition([-1, 2, 7, 10])
    ((-1, 2), (0, 8))
    >>> decomposition([4, 9, 13]) is None
    True
    """
    raw = frozenset(values)
    if len(raw)<3:
        return None
    base = min(raw)
    s = frozenset(x-base for x in raw)
    mandatory, possible = kernel(raw)
    choices = sorted(possible-{0})
    for size in range(1,len(choices)+1):
        for rest in combinations(choices,size):
            right = (0,)+rest
            left = {a for a in s if all(a+b in s for b in rest)}
            if len(left)<2 or not mandatory <= left:
                continue
            if {a+b for a in left for b in right} == s:
                return tuple(sorted(a+base for a in left)),right
    return None
