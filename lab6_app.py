
from flask import Flask, render_template_string
import requests
import requests_cache

# --------------------------------
# CACHING CONFIGURATION
# --------------------------------

requests_cache.install_cache(
    "crime_api_cache",
    backend="sqlite",
    expire_after=36000
)

app = Flask(__name__)

# --------------------------------
# API SETTINGS
# --------------------------------

DATE = "2026-09"
LAT = "51.52369"
LNG = "-0.0395857"

# --------------------------------
# HOME PAGE
# --------------------------------

@app.route("/")
def home():

    # Get crime records
    crime_url = (
        "https://data.police.uk/api/crimes-street/"
        f"all-crime?lat={LAT}&lng={LNG}&date={DATE}"
    )

    response = requests.get(crime_url, timeout=20)
    response.raise_for_status()

    crimes = response.json()

    # Get category names
    category_url = (
        "https://data.police.uk/api/crime-categories"
        f"?date={DATE}"
    )

    category_response = requests.get(
        category_url, timeout=20
    )
    category_response.raise_for_status()

    categories = category_response.json()

    category_names = {
        item["url"]: item["name"]
        for item in categories
    }

    # Calculate category statistics
    category_stats = {}

    for crime in crimes:
        category = crime["category"]

        category_stats[category] = (
            category_stats.get(category, 0) + 1
        )

    sorted_categories = sorted(
        category_stats.items(),
        key=lambda item: item[1],
        reverse=True
    )

    # Calculate outcome statistics
    outcome_stats = {
        "No outcome recorded": 0
    }

    for crime in crimes:
        outcome = crime.get("outcome_status")

        if not outcome:
            outcome_stats["No outcome recorded"] += 1
        else:
            name = outcome["category"]
            outcome_stats[name] = (
                outcome_stats.get(name, 0) + 1
            )

    # Prepare webpage
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Crime Statistics Dashboard</title>

        <style>
            body {
                font-family: Arial;
                background: #f2f2f2;
                margin: 30px;
            }

            h1, h2 {
                color: #243b55;
            }

            .card {
                background: white;
                padding: 20px;
                margin-bottom: 20px;
                border-radius: 8px;
            }

            table {
                width: 100%;
                border-collapse: collapse;
            }

            th, td {
                padding: 12px;
                border-bottom: 1px solid #ddd;
                text-align: left;
            }

            th {
                background: #243b55;
                color: white;
            }
        </style>
    </head>

    <body>

        <h1>UK Police Crime Statistics</h1>

        <div class="card">
            <h2>API Information</h2>
            <p>Location: {{ lat }}, {{ lng }}</p>
            <p>Date: {{ date }}</p>
            <h2>Total Incidents: {{ total }}</h2>
        </div>

        <div class="card">
            <h2>Crime Category Statistics</h2>

            <table>
                <tr>
                    <th>Category</th>
                    <th>Incidents</th>
                </tr>

                {% for name, count in categories %}
                <tr>
                    <td>{{ name }}</td>
                    <td>{{ count }}</td>
                </tr>
                {% endfor %}
            </table>
        </div>

        <div class="card">
            <h2>Crime Outcome Statistics</h2>

            <table>
                <tr>
                    <th>Outcome</th>
                    <th>Records</th>
                </tr>

                {% for name, count in outcomes %}
                <tr>
                    <td>{{ name }}</td>
                    <td>{{ count }}</td>
                </tr>
                {% endfor %}
            </table>
        </div>

    </body>
    </html>
    """,
    lat=LAT,
    lng=LNG,
    date=DATE,
    total=len(crimes),
    categories=[
        (category_names.get(name, name), count)
        for name, count in sorted_categories
    ],
    outcomes=list(outcome_stats.items())
    )


# --------------------------------
# RUN FLASK APPLICATION
# --------------------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

