def qebm(entropy, stability, trigger, pbi=0.0, mood_penalty=0.0):
    return round((entropy * trigger) + stability + pbi - mood_penalty, 4)

