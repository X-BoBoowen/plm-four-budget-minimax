"""Exact finite sanity checks for products of finite threshold classes."""

from itertools import combinations, product


def product_threshold_class(blocks, points_per_block):
    """Return all block-product thresholds as immutable bit vectors.

    Coordinates are block-major.  In each block, threshold t in {0,...,N}
    labels coordinate x by 1{x >= t}.
    """
    if blocks < 1 or points_per_block < 1:
        raise ValueError("blocks and points_per_block must be positive")
    concepts = []
    for thresholds in product(range(points_per_block + 1), repeat=blocks):
        bits = tuple(
            int(x >= thresholds[block])
            for block in range(blocks)
            for x in range(points_per_block)
        )
        concepts.append(bits)
    return tuple(concepts)


def vc_dimension(concepts, domain_size):
    """Compute VC dimension by exhaustive trace enumeration."""
    if not concepts:
        return 0
    if any(len(c) != domain_size for c in concepts):
        raise ValueError("concept/domain mismatch")
    for size in range(domain_size, 0, -1):
        target = 1 << size
        for coordinates in combinations(range(domain_size), size):
            traces = {
                tuple(concept[index] for index in coordinates)
                for concept in concepts
            }
            if len(traces) == target:
                return size
    return 0
