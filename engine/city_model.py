import random
from datetime import datetime


class CityModel:
    """
    Nairobi City Traffic Simulation Engine

    PURPOSE:
    - Compute traffic state ONLY
    - No explanations
    - No narrative
    - No forecasting text

    OUTPUT:
    - Structured numeric + categorical data
    """

    def __init__(self):
        # Nairobi peak structure
        self.peaks = {
            "morning": (6, 10),
            "evening": (16, 19)
        }

        # Road baseline congestion tendencies
        self.roads = {
            "Waiyaki Way": 0.70,
            "Uhuru Highway": 0.78,
            "Thika Road": 0.85,
            "Mombasa Road": 0.88,
            "Ngong Road": 0.72,
            "Jogoo Road": 0.68,
            "CBD Core": 0.80
        }

    # ----------------------------
    # TIME STATE CLASSIFICATION
    # ----------------------------
    def time_state(self, hour: int) -> str:
        if self.peaks["morning"][0] <= hour <= self.peaks["morning"][1]:
            return "MORNING_PEAK"

        if self.peaks["evening"][0] <= hour <= self.peaks["evening"][1]:
            return "EVENING_PEAK"

        if 10 < hour < 16:
            return "MIDDAY"

        return "NIGHT"

    # ----------------------------
    # GLOBAL MULTIPLIER
    # ----------------------------
    def time_multiplier(self, state: str) -> float:
        return {
            "MORNING_PEAK": 1.00,
            "EVENING_PEAK": 1.05,
            "MIDDAY": 0.60,
            "NIGHT": 0.30
        }[state]

    # ----------------------------
    # WEATHER IMPACT
    # ----------------------------
    def weather_multiplier(self, weather: str) -> float:
        return {
            "clear": 1.00,
            "drizzle": 1.10,
            "rain": 1.25,
            "heavy_rain": 1.45
        }.get(weather, 1.00)

    # ----------------------------
    # NOISE (REALISM LAYER)
    # ----------------------------
    def noise(self) -> float:
        return random.uniform(-0.06, 0.06)

    # ----------------------------
    # ROAD SCORE ENGINE
    # ----------------------------
    def road_score(self, base: float, multiplier: float) -> float:
        score = base * multiplier + self.noise()
        return max(0.05, min(1.0, score))

    # ----------------------------
    # LABEL SYSTEM
    # ----------------------------
    def label(self, score: float) -> str:
        if score >= 0.80:
            return "HIGH"
        if score >= 0.55:
            return "MODERATE"
        return "LOW"

    # ----------------------------
    # MAIN ENTRY POINT
    # ----------------------------
    def predict(self, hour: int = None, weather: str = "clear") -> dict:
        """
        RETURNS PURE STRUCTURED DATA ONLY
        """

        if hour is None:
            hour = datetime.now().hour

        state = self.time_state(hour)

        multiplier = self.time_multiplier(state) * self.weather_multiplier(weather)

        road_states = {}
        total = 0

        for road, base in self.roads.items():
            score = self.road_score(base, multiplier)
            road_states[road] = round(score, 2)
            total += score

        avg = total / len(self.roads)

        return {
            "hour": hour,
            "state": state,
            "weather": weather,
            "city_score": round(avg, 2),
            "label": self.label(avg),
            "roads": road_states
        }