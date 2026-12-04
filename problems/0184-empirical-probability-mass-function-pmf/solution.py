import numpy as np
def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    pmf = []
    if len(samples) == 0:
        return []

    else:
        n = len(samples)
        for i in range(n):
            count = 0
            initial = samples[i]
            for j in samples:
                if j == initial:
                    count += 1
            prob = count / n 
            pmf.append((samples[i], prob))
        pmf = sorted(list(set(pmf)))
        return pmf