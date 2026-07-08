from flask import Flask, render_template, request
import json

app = Flask(__name__)

# Load all cities from data.json
with open('data.json', 'r', encoding='utf-8') as f:
    water_data = json.load(f)

def get_water_status(ph, tds):
    if isinstance(ph, str):
        return "Data not available"
    if 6.5 <= ph <= 8.5 and tds < 500:
        return "Safe to drink"
    elif 6.0 <= ph <= 9.0 and tds < 1000:
        return "Caution: Use water filter"
    else:
        return "Not Safe to drink"

@app.route("/", methods=["GET", "POST"]) # <-- This line is important
def home():
    result = None
    cities = sorted(water_data.keys()) # Loads ALL cities from data.json

    if request.method == "POST":
        city = request.form["city"].lower().strip()
        if city in water_data:
            data = water_data[city]
            result = {
                "city": city.title(),
                "state": data["state"],
                "ph": data["ph"],
                "tds": data["tds"],
                "status": get_water_status(data["ph"], data["tds"])
            }
        else:
            result = {"city": city.title(), "state": "N/A", "ph": "N/A", "tds": "N/A", "status": "Data not available"}

    return render_template("index.html", result=result, cities=cities)

if __name__ == "__main__":
    app.run(debug=True)