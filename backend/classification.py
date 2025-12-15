def classify_state(dp):
    if dp < 0.25: return "Stability Mode"
    if dp < 0.50: return "Balanced Mode"
    if dp < 0.75: return "Exploration Mode"
    return "Chaos Mode"
