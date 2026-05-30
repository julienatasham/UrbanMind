from engine.city_model import CityModel


class CityForecast:
    """
    Deterministic forecasting engine (NO LLM).
    """

    def __init__(self):
        self.model = CityModel()

    def predict_next_hours(self, start_hour, horizon=6, weather="clear"):
        result = []

        for i in range(horizon):
            h = (start_hour + i) % 24

            p = self.model.predict(h, weather)

            result.append({
                "hour": h,
                "congestion": p["congestion_score"],
                "label": p["label"],
                "context": p["context"]
            })

        return result