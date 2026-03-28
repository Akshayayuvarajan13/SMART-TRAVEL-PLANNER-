from flask import Flask, render_template, request

app = Flask(__name__)

# 🌍 DATASET
travel_data = [
    {"country": "india", "place": "Taj Mahal", "cost": 1000, "days": 1},
    {"country": "india", "place": "Kerala", "cost": 1500, "days": 2},
    {"country": "france", "place": "Eiffel Tower", "cost": 5000, "days": 1},
    {"country": "france", "place": "Louvre Museum", "cost": 4000, "days": 1},
    {"country": "usa", "place": "Statue of Liberty", "cost": 7000, "days": 1},
    {"country": "usa", "place": "Grand Canyon", "cost": 6000, "days": 2},
    {"country": "japan", "place": "Mount Fuji", "cost": 8000, "days": 2},
    {"country": "japan", "place": "Tokyo Tower", "cost": 5000, "days": 1}
]

# Dropdown countries
countries = sorted(list(set([p["country"] for p in travel_data])))

@app.route('/')
def home():
    return render_template("index.html", countries=countries)

@app.route('/plan', methods=['POST'])
def plan():
    country = request.form['country']
    budget = int(request.form['budget'])
    days = int(request.form['days'])

    places = [p for p in travel_data if p["country"] == country]

    selected = []
    total_cost = 0

    for p in places:
        if total_cost + p["cost"] <= budget:
            selected.append(p)
            total_cost += p["cost"]

    labels = [p["place"] for p in selected]
    costs = [p["cost"] for p in selected]
    days_data = [p["days"] for p in selected]

    return render_template(
        "result.html",
        selected=selected,
        total_cost=total_cost,
        labels=labels,
        costs=costs,
        days_data=days_data,
        country=country.title(),
        days=days
    )

if __name__ == "__main__":
    app.run(debug=True)