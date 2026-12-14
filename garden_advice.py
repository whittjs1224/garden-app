"""Garden Advice: gardening tips based on the season and the plant type.

The user enters a season and a plant type. The program prints advice for
each, plus some plants that grow well in that season.
"""

# Advice for each season. Add a new season by adding a new entry.
SEASON_ADVICE = {
    "spring": "Prepare your beds with compost and start sowing seeds.",
    "summer": "Water your plants regularly and provide some shade.",
    "autumn": "Plant bulbs for next year and clear fallen leaves.",
    "winter": "Protect your plants from frost with covers.",
}

# Advice for each type of plant.
PLANT_ADVICE = {
    "flower": "Use fertiliser to encourage blooms.",
    "vegetable": "Keep an eye out for pests!",
    "herb": "Pick leaves often to keep the plant bushy.",
}

# Plants that grow well in each season.
SEASON_PLANTS = {
    "spring": ["peas", "lettuce", "tulips"],
    "summer": ["tomatoes", "basil", "sunflowers"],
    "autumn": ["garlic", "kale", "pansies"],
    "winter": ["onions", "winter jasmine", "hellebores"],
}


def ask(prompt, options):
    """Ask until the user types one of the options; return it in
    lower case."""
    choices = ", ".join(options)
    while True:
        answer = input(f"{prompt} ({choices}): ").strip().lower()
        if answer in options:
            return answer
        print(f"Sorry, please choose one of: {choices}.")


def season_advice(season):
    """Return the advice for a season."""
    return SEASON_ADVICE.get(season, "No advice for this season.")


def plant_advice(plant_type):
    """Return the advice for a type of plant."""
    return PLANT_ADVICE.get(plant_type, "No advice for this type of plant.")


def recommended_plants(season):
    """Return a sentence naming plants that grow well in the season."""
    plants = SEASON_PLANTS.get(season)
    if not plants:
        return "No plant suggestions for this season."
    return f"Plants that do well in {season}: {', '.join(plants)}."


def main():
    """Ask for the season and plant type, then print the advice."""
    season = ask("Enter the season", list(SEASON_ADVICE))
    plant_type = ask("Enter the plant type", list(PLANT_ADVICE))
    print()
    print(season_advice(season))
    print(plant_advice(plant_type))
    print(recommended_plants(season))


# Run main() only when this file is run directly, not when imported.
if __name__ == "__main__":
    main()
