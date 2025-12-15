def trigger_influence(before, after):
    if before == 0:
        return 0
    return round((after - before) / before, 4)
