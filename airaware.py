"""AirAware: monitor, understand and predict air quality (India AQI scale)."""

AQI = [0, 50, 100, 200, 300, 400, 500]
PM25 = [0, 30, 60, 90, 120, 250, 380]
PM10 = [0, 50, 100, 250, 350, 430, 510]
LEVELS = [
    (50, "Good: enjoy outdoors"),
    (100, "Satisfactory: fine for most"),
    (200, "Moderate: limit heavy exercise"),
    (300, "Poor: reduce time outdoors"),
    (400, "Very poor: avoid outdoor exercise"),
    (500, "Severe: stay indoors"),
]


def sub_index(value, limits):
    for i in range(1, 7):
        if value <= limits[i]:
            step = (value - limits[i - 1]) / (limits[i] - limits[i - 1])
            return round(AQI[i - 1] + step * (AQI[i] - AQI[i - 1]))
    return 500


def level(aqi):
    return next(text for top, text in LEVELS if aqi <= top)


def predict(past):
    trend = (past[-1] - past[0]) / max(len(past) - 1, 1)
    return max(0, min(500, round(past[-1] + trend)))


def ask(prompt):
    """Repeat the question until one or more non-negative numbers are entered."""
    while True:
        try:
            numbers = [float(x) for x in input(prompt).split()]
            if numbers and all(0 <= n < float("inf") for n in numbers):
                return numbers
        except ValueError:
            pass
        print("Please enter numbers of 0 or more.")


def main():
    print("=== AirAware ===")
    pm25 = ask("PM2.5 (µg/m³, 24-hour average): ")[0]
    pm10 = ask("PM10 (µg/m³, 24-hour average): ")[0]
    aqi = max(sub_index(pm25, PM25), sub_index(pm10, PM10))
    print(f"\nProvisional AQI: {aqi} - {level(aqi)}")

    past = ask("\nAQI for past days, oldest first (e.g. 120 135 150): ")
    estimate = predict(past)
    print(f"Tomorrow's rough estimate: {estimate} - {level(estimate)}")


if __name__ == "__main__":
    main()
