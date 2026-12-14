
import pandas as pd
import random
from datetime import date, timedelta
from pathlib import Path

# Make sample data reproducible
random.seed(42)

# Available events
events = [
    "AI Workshop",
    "Python Workshop",
    "Web Development Workshop"
]

# Available departments
departments = [
    "ECE",
    "CSE",
    "IT",
    "EEE",
    "MECH"
]

records = []

# Generate 150 registrations
for i in range(1, 151):

    reg_id = f"REG{i:03d}"

    event = random.choice(events)

    department = random.choice(departments)

    year = random.randint(1, 4)

    registered_on = date(2026, 12, 1) + timedelta(
        days=random.randint(0, 20)
    )

    attended = random.choices(
        ["Yes", "No"],
        weights=[75, 25]
    )[0]

    if attended == "Yes":
        feedback = random.randint(1, 5)
    else:
        feedback = None

    records.append({
        "reg_id": reg_id,
        "event_name": event,
        "department": department,
        "year_of_study": year,
        "registered_on": registered_on,
        "attended": attended,
        "feedback_score": feedback
    })

# Convert records into DataFrame
df = pd.DataFrame(records)

# Create data folder
Path("data").mkdir(exist_ok=True)

# Save as CSV
df.to_csv(
    "data/event_registrations.csv",
    index=False
)

print("Dataset created successfully!")
print("Total registrations:", len(df))
print(df.head())
