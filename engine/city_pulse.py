# engine/city_pulse.py

from datetime import datetime, timedelta


def compute_city_pulse(text: str, horizon_minutes: int = 30) -> dict:
    """
    UrbanMind Predictive City Pulse
    -------------------------------
    Produces:
    - current estimated congestion
    - short-term forecast (next 30–60 mins)

    This is a rule-based predictive model (not real-time data).
    """

    text = text.lower()
    now = datetime.now()
    hour = now.hour

    # =========================
    # 🌡️ CURRENT CITY STATE MODEL
    # =========================

    if 6 <= hour <= 10:
        base_now = 85
        period = "morning_peak"

        trend = -10  # easing after morning rush

    elif 11 <= hour <= 15:
        base_now = 55
        period = "midday"

        trend = 5  # slight build-up

    elif 16 <= hour <= 20:
        base_now = 90
        period = "evening_peak"

        trend = -5  # starting to decline after peak

    else:
        base_now = 30
        period = "night_low"

        trend = -2  # stable low movement

    # =========================
    # 📍 ZONE DETECTION
    # =========================

    zones = {
        "cbd": 100,
        "westlands": 80,
        "waiyaki": 85,
        "thika": 90,
        "mombasa": 88,
        "ngong": 75
    }

    zone = "general"
    zone_factor = 60

    for z in zones:
        if z in text:
            zone = z
            zone_factor = zones[z]
            break

    # =========================
    # 🧠 CURRENT SCORE
    # =========================

    current_score = int((base_now + zone_factor) / 2)

    if "accident" in text or "blocked" in text:
        current_score = min(100, current_score + 12)

    if "clear" in text or "empty" in text:
        current_score = max(10, current_score - 15)

    # =========================
    # 🔮 PREDICTION ENGINE
    # =========================

    steps = max(1, horizon_minutes // 15)

    forecast_scores = []
    score = current_score

    for i in range(steps):
        score = score + trend

        # clamp values
        score = max(0, min(100, score))

        forecast_scores.append({
            "time_ahead_min": (i + 1) * 15,
            "predicted_score": int(score)
        })

    # =========================
    # 📊 FINAL CLASSIFICATION
    # =========================

    def level(s):
        if s < 40:
            return "low"
        elif s < 70:
            return "moderate"
        return "high"

    return {
        "timestamp": now.isoformat(),
        "zone": zone,
        "current_score": current_score,
        "current_level": level(current_score),
        "forecast": forecast_scores,
        "confidence": "simulated_predictive_model"
    }