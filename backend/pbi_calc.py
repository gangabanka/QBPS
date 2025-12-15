def physiological_behavior_index(hrv, sleep_quality, resting_hr):
    if resting_hr == 0: return 0
    return round((hrv * sleep_quality) / resting_hr, 4)

