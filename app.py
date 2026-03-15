from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "9fa10e03f4a0d042c9186525d39b7710"

@app.route("/", methods=["GET","POST"])
def index():
    weather = None

    if request.method == "POST":
        city = request.form["city"]

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        weather = {
            "city": city,
            "temperature": data["main"]["temp"],
            "description": data["weather"][0]["description"]
        }

    return render_template("index.html", weather=weather)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)