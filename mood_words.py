POSITIVE = {
    "bien", "feliz", "genial", "increíble", "contento", "motiv", "emocion", "cool", "chido", "perfecto", "amo"
}
NEGATIVE = {
    "mal", "triste", "fatal", "cansad", "deprim", "enoj", "ansios", "horrible", "odio", "solo"
}
CHAOS = {
    "caos", "loco", "wtf", "random", "confuso", "desastre", "explota", "ruido", "tormenta", "apocalipsis"
}

def score_mood(text: str) -> dict:
    t = text.lower()
    pos = sum(1 for w in POSITIVE if w in t)
    neg = sum(1 for w in NEGATIVE if w in t)
    cha = sum(1 for w in CHAOS if w in t)
    return {"pos": pos, "neg": neg, "chaos": cha}

def classify(scores: dict) -> str:
    # Prioriza "chaos" si está fuerte
    if scores["chaos"] >= max(scores["pos"], scores["neg"]) and scores["chaos"] > 0:
        return "chaotic"
    if scores["pos"] > scores["neg"]:
        return "happy"
    if scores["neg"] > scores["pos"]:
        return "sad"
    return "neutral"
