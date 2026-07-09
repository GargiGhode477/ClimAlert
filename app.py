from flask import Flask, render_template, request
import requests
import joblib

app = Flask(__name__)

# -----------------------------
# OpenWeather API Key
# -----------------------------
API_KEY = "Your API Key"

# -----------------------------
# Load ML Models
# -----------------------------
dt_model = joblib.load("models/decision_tree.pkl")
rf_model = joblib.load("models/random_forest.pkl")
condition_encoder = joblib.load("models/condition_encoder.pkl")
advice_encoder = joblib.load("models/advice_encoder.pkl")


# -----------------------------
# Get Weather Data
# -----------------------------
def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    return response.json()


# -----------------------------
# Home Page
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def index():

    weather = None
    advice = None

    if request.method == "POST":

        city = request.form["city"]

        data = get_weather(city)

        if str(data.get("cod")) == "200":

            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            condition = data["weather"][0]["main"]

            # Encode weather condition
            try:
                condition_encoded = condition_encoder.transform([condition])[0]
            except:
                condition_encoded = 0

            # Features
            features = [[temp, humidity, condition_encoded]]

            # ML Predictions
           # Use Random Forest as the final AI prediction
            prediction = rf_model.predict(features)
            advice = advice_encoder.inverse_transform(prediction)[0]

            weather = {
                "city": city,
                "temp": temp,
                "humidity": humidity,
                "condition": condition
            }

        else:

            weather = {
                "city": city,
                "temp": "--",
                "humidity": "--",
                "condition": "Invalid City"
            }

    return render_template(
        "index.html",
        weather=weather,
        advice=advice
)



if __name__ == "__main__":
    app.run(debug=True)