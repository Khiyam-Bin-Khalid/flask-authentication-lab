
import requests
from pprint import pprint

# --------------------------------
# TASK 1: Retrieve Crime Records
# --------------------------------

date = "2026-09"

url = (
    "https://data.police.uk/api/crimes-street/"
    "all-crime?lat=51.52369&lng=-0.0395857&date=" + date
)

response = requests.get(url, timeout=20)

if not response.ok:
    print("Crime API failed:", response.status_code)
    raise SystemExit

crimes = response.json()

print("\nTotal incidents:", len(crimes))
print("\nFirst three crime records:")
pprint(crimes[:3])


# --------------------------------
# TASK 2: Retrieve Crime Categories
# --------------------------------

categories_url = (
    "https://data.police.uk/api/crime-categories"
    "?date=" + date
)

category_response = requests.get(
    categories_url, timeout=20
)

if not category_response.ok:
    print("Category API failed:",
          category_response.status_code)
    raise SystemExit

category_data = category_response.json()

# Convert category identifiers into readable names
category_names = {
    item["url"]: item["name"]
    for item in category_data
}

# Count incidents by category
category_stats = {}

for crime in crimes:
    category = crime["category"]

    category_stats[category] = (
        category_stats.get(category, 0) + 1
    )

# Sort categories by incident count
sorted_categories = sorted(
    category_stats.items(),
    key=lambda item: item[1],
    reverse=True
)

print("\n--- CRIME CATEGORY STATISTICS ---")

for category, count in sorted_categories:
    name = category_names.get(category, category)
    print(name, ":", count)

# Total incidents
total_incidents = sum(category_stats.values())

print("\nTotal incidents counted:", total_incidents)

# Highest category
if sorted_categories:
    highest_category, highest_count = sorted_categories[0]

    print(
        "Highest crime category:",
        category_names.get(highest_category, highest_category)
    )
    print("Highest category count:", highest_count)


# --------------------------------
# TASK 3: Analyse Crime Outcomes
# --------------------------------

outcome_stats = {
    "No outcome recorded": 0
}

for crime in crimes:

    outcome = crime.get("outcome_status")

    if not outcome:
        outcome_stats["No outcome recorded"] += 1

    else:
        outcome_name = outcome["category"]

        outcome_stats[outcome_name] = (
            outcome_stats.get(outcome_name, 0) + 1
        )

print("\n--- CRIME OUTCOME STATISTICS ---")

for outcome, count in outcome_stats.items():
    print(outcome, ":", count)

# Find the most frequent outcome
if outcome_stats:
    highest_outcome = max(
        outcome_stats,
        key=outcome_stats.get
    )

    print("\nMost frequent outcome:", highest_outcome)
    print("Number of records:", outcome_stats[highest_outcome])

# Calculate percentage without outcomes
total_crimes = len(crimes)

if total_crimes > 0:
    no_outcome = outcome_stats["No outcome recorded"]

    percentage = (no_outcome / total_crimes) * 100

    print(
        "Percentage without outcome:",
        round(percentage, 2), "%"
    )
else:
    print("No crime records available.")
