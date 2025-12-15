import statistics

def stability_index(freq):
    if len(freq) <= 1:
        return 1.0
    std = statistics.pstdev(freq)
    return round(1 / (1 + std), 4)
