# Sumset kernel

Find two nonsingleton finite integer sets whose pairwise sums, with duplicates
removed, equal the input. Standard-library Python 3.10 or later.

    >>> from sumset_kernel import kernel, decomposition
    >>> decomposition([-1, 2, 7, 10])
    ((-1, 2), (0, 8))
    >>> decomposition([4, 9, 13]) is None
    True

After subtracting the minimum and orienting the smallest positive offset on
the left, a right-hand offset must translate both zero and that first offset
into the set. If no remaining positive right candidate can reach a specific
point, this point must belong to the left factor. Delete the incompatible
right candidates and repeat to a fixed point.

The residual search tests all subsets of the remaining right candidates
(with zero mandatory). There is no need to enumerate left subsets: for
each choice, the maximal compatible left set gives the greatest possible
coverage. The search is exact and can be exponential in the remaining
number of candidates. Empty and singleton inputs are not decomposable
into two nonsingleton sets.

Run `python -m unittest` and `python -m doctest README.md sumset_kernel.py`.
The test oracle constructs every admissible pair of factors for normalized
integer sets of diameter at most 10, independently of the pruning algorithm.
