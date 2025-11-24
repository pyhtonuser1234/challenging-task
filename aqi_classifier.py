

# AQI Classifier using only dictionary & lists
# No imports, no file saving, pure basic Python

# AQI categories stored using list of dictionaries
aqi_data = [
    {"low": 0,   "high": 50,  "category": "Good",
     "message": "Air quality is satisfactory."},

    {"low": 51,  "high": 100, "category": "Moderate",
     "message": "Acceptable but may affect sensitive people."},

    {"low": 101, "high": 150, "category": "Unhealthy for Sensitive Groups",
     "message": "May cause health issues for sensitive groups."},

    {"low": 151, "high": 200, "category": "Unhealthy",
     "message": "Everyone may experience health effects."},

    {"low": 201, "high": 300, "category": "Very Unhealthy",
     "message": "Health alert: serious health effects possible."},

    {"low": 301, "high": 500, "category": "Hazardous",
     "message": "Emergency conditions: health warnings for everyone."},
]


# Function to classify AQI
def classify_aqi(aqi):
    # Negative values not allowed
    if aqi < 0:
        return "Invalid AQI", "AQI cannot be negative."

    # Search for correct range
    for item in aqi_data:
        if item["low"] <= aqi <= item["high"]:
            return item["category"], item["message"]

    # Values above 500
    if aqi > 500:
        return "Beyond Index", "AQI extremely hazardous."

    return "Unknown", "Cannot classify AQI."


# MAIN PROGRAM (Menu-driven)
while True:
    print("\n--- AIR QUALITY LEVEL CLASSIFIER ---")
    print("1. Enter AQI value")
    print("2. Classify multiple AQI values")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        aqi = float(input("Enter AQI value: "))
        category, message = classify_aqi(aqi)
        print("\nAQI:", aqi)
        print("Category:", category)
        print("Message:", message)

    elif choice == "2":
        values = input("Enter AQI values separated by commas: ")
        values_list = values.split(",")

        print("\n--- RESULTS ---")
        for v in values_list:
            v = v.strip()
            if v == "":
                continue
            aqi = float(v)
            category, message = classify_aqi(aqi)
            print("\nAQI:", aqi)
            print("Category:", category)
            print("Message:", message)

    elif choice == "3":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")
