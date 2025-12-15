from math import log2

def calculate_entropy(seq):
    freq = {}
    for a in seq:
        freq[a] = freq.get(a, 0) + 1

    total = len(seq)
    entropy = 0
    for c in freq.values():
        p = c / total
        entropy -= p * log2(p)
    return round(entropy, 4)
