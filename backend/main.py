from fastapi import FastAPI
from entropy_calc import calculate_entropy
from stability_index import stability_index
from trigger_influence import trigger_influence
from pbi_calc import physiological_behavior_index
from qebm_model import qebm
from classification import classify_state

app = FastAPI()

@app.post("/analyze")
def analyze(data: dict):
    entropy = calculate_entropy(data["actions"])
    stability = stability_index(data["behavior_freq"])
    trigger = trigger_influence(data["before"], data["after"])
    pbi = physiological_behavior_index(
        data["hrv"], data["sleep_quality"], data["resting_hr"]
    )

    dp = qebm(entropy, stability, trigger, pbi, data["mood_penalty"])
    state = classify_state(dp)

    return {
        "entropy": entropy,
        "stability": stability,
        "trigger": trigger,
        "pbi": pbi,
        "decision_probability": dp,
        "state": state
    }
