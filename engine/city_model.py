# engine/city_model.py

from datetime import datetime


class CityIntelligenceModel:
    """
    Deterministic predictive model for Nairobi traffic + weather inference.
    This is NOT ML yet — it's a structured intelligence engine.
    """

    def predict(self, text: str) -> dict:

        text = text.lower()
        hour = datetime.now().hour

        # -------------------------
        # 🌆 TRAFFIC MODEL
        # -------------------------

        if 7 <= hour <= 10:
            traffic = 85
            phase = "morning_peak"

        elif 16 <= hour <= 19:
            traffic = 90
            phase = "evening_peak"

        elif 11 <= hour <= 15:
            traffic = 55
            phase = "midday_flow"

        else:
            traffic = 30
            phase = "night_low"

        # zone boost
        if "cbd" in text:
            traffic += 5
        if "waiyaki" in text:
            traffic += 7
        if "thika" in text:
            traffic += 6

        traffic = min(100, traffic)

        # -------------------------
        # 🌧 WEATHER MODEL (simple heuristic)
        # -------------------------

        if "rain" in text or "raining" in text:
            rain = 0.7
        elif hour >= 18 or hour <= 6:
            rain = 0.3  # higher uncertainty at night
        else:
            rain = 0.2

        # -------------------------
        # 🧠 INTELLIGENCE OUTPUT
        # -------------------------

        fact = f"Nairobi follows predictable congestion cycles based on commuter peaks."

        model = f"Detected phase: {phase}. Zone-adjusted mobility pressure applied."

        prediction = (
            f"Traffic score ~{traffic}/100. "
            f"Expected conditions: {'high congestion' if traffic > 70 else 'moderate to low flow'}."
        )

        return {
            "fact": fact,
            "model": model,
            "prediction": prediction,
            "traffic_score": traffic,
            "rain_probability": round(rain, 2),
            "phase": phase
        }