import random
from mood_words import score_mood, classify
from ascii_art import ART, FORECAST_LINES
from storage import add_entry, stats

def pick_forecast(label: str) -> str:
    line = random.choice(FORECAST_LINES[label])
    extra = random.choice([
        "Nivel de rareza: " + random.choice(["bajo", "medio", "alto", "ABSURDO"]),
        "Índice de vibra: " + str(random.randint(1, 10)) + "/10",
        "Consejo del día: " + random.choice(["respira", "camina", "escribe 2 líneas", "apaga el cel 5 min", "haz algo mini"])
    ])
    return f"{line}\n{extra}"

def show_stats():
    total, counts, last = stats()
    print("\n--- Historial ---")
    print(f"Entradas: {total}")
    if total:
        for k in ["happy", "neutral", "sad", "chaotic"]:
            print(f"  {k}: {counts.get(k, 0)}")
        print("\nÚltimas 5:")
        for e in last:
            print(f" - {e['timestamp']} | {e['label']} | {e['text'][:40]}")

def main():
    print("Mood-to-ASCII Weather ☁️  (sin internet)\n")
    text = input("¿Cómo te sientes hoy? (texto libre): ").strip()
    if not text:
        print("No pusiste nada. Clima: Niebla de silencio.")
        return

    scores = score_mood(text)
    label = classify(scores)

    print("\n" + ART[label])
    print(f"Clasificación: {label} | score={scores}")
    print("\nPronóstico raro:")
    print(pick_forecast(label))

    add_entry(text, label, scores)
    show_stats()

if __name__ == "__main__":
    main()
