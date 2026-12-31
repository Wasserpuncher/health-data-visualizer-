# health_data_visualizer.py
import csv
import math
import os
import statistics
from datetime import datetime
import matplotlib.pyplot as plt

# CSV-Datei einlesen
def read_data(filename="health_data.csv"):
    data = []
    with open(filename, newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                entry = {
                    "Date": datetime.strptime(row["Date"], "%Y-%m-%d"),
                    "Sleep_Hours": float(row["Sleep_Hours"]),
                    "Exercise_Min": float(row["Exercise_Min"]),
                    "Screen_Hours": float(row["Screen_Hours"]),
                    "Healthy_Meals": int(row["Healthy_Meals"])
                }
                times = (entry["Sleep_Hours"], entry["Exercise_Min"], entry["Screen_Hours"])
                if entry["Healthy_Meals"] < 0 or any(not math.isfinite(t) or t < 0 for t in times):
                    raise ValueError
                data.append(entry)
            except (KeyError, TypeError, ValueError):
                print(f"Ungültige Eingabe in Zeile {reader.line_num}. Die Zeile wird übersprungen.")
    return data

# Gesundheitsbewertung (ohne KI)
def compute_health_score(entry):
    sleep = entry["Sleep_Hours"]
    exercise = entry["Exercise_Min"]
    screen = entry["Screen_Hours"]
    meals = entry["Healthy_Meals"]

    score = 0
    # Schlaf optimal 7 Stunden +- 1
    if 6 <= sleep <= 8:
        score += 40
    elif 5 <= sleep < 6 or 8 < sleep <= 9:
        score += 25
    else:
        score += 10

    # Mindestens 30 Min Sport = 30 Punkte
    if exercise >= 30:
        score += 30
    elif exercise >= 15:
        score += 15

    # Bildschirmzeit weniger als 4 Stunden = 30 Punkte
    if screen <= 4:
        score += 30
    elif screen <= 6:
        score += 15

    # Gesunde Mahlzeiten pro Tag, je 5 Punkte, max 20
    meals_points = min(20, meals * 5)
    score += meals_points

    return score

# Gesamtdaten analysieren
def analyze_data(data):
    scores = [compute_health_score(d) for d in data]
    avg_score = round(statistics.mean(scores), 2) if scores else 0
    return scores, avg_score

# Diagramm erstellen
def plot_scores(dates, scores):
    plt.figure(figsize=(10,5))
    plt.plot(dates, scores, marker='o', linestyle='-', color='dodgerblue')
    plt.title("Gesundheitsscore pro Tag (max 120 Punkte)")
    plt.xlabel("Datum")
    plt.ylabel("Score")
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig("health_scores.png")
    print("Diagramm gespeichert als health_scores.png")

# Hauptprogramm
def main():
    filename = "health_data.csv"
    if not os.path.isfile(filename):
        print("Bitte erstelle eine Datei 'health_data.csv' mit folgenden Spalten:")
        print("Date, Sleep_Hours, Exercise_Min, Screen_Hours, Healthy_Meals")
        print("Beispiel:")
        print("2025-10-01, 7.5, 40, 3, 3")
        return

    data = read_data(filename)
    if not data:
        print("Keine gültigen Daten in der Datei.")
        return

    scores, avg_score = analyze_data(data)
    print(f"Durchschnittlicher Gesundheitsscore: {avg_score} von 120 Punkten")
    dates = [d["Date"] for d in data]
    plot_scores(dates, scores)

if __name__ == "__main__":
    main()
