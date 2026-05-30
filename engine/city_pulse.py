import pandas as pd
from engine.city_model import CityModel

model = CityModel()


def generate_congestion_timeline(weather="clear"):
    """
    Generates a 24-hour simulated congestion timeline
    using the same intelligence engine as the chatbot.
    """

    hours = list(range(24))

    data = []

    for h in hours:
        prediction = model.predict(h, weather=weather)

        data.append({
            "hour": h,
            "congestion": prediction["congestion_score"],
            "label": prediction["label"],
            "weather": weather
        })

    df = pd.DataFrame(data)
    df = df.set_index("hour")

    return df


def generate_multi_weather_timeline():
    """
    Optional: compares how weather changes congestion patterns.
    Useful for Streamlit sliders later.
    """

    scenarios = ["clear", "rain", "heavy_rain"]

    result = {}

    for w in scenarios:
        result[w] = generate_congestion_timeline(weather=w)["congestion"]

    return pd.DataFrame(result)