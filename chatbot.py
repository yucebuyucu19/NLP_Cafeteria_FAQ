import json
import re

with open("data/faq.json", "r", encoding="utf-8") as file:
    faq = json.load(file)


def preprocess(text):
    text = text.lower()
    tokens = re.findall(r"[a-z]+", text)
    return tokens


def detect_intent(tokens):

    unsupported = [
        "price", "prices", "cost", "calories",
        "ingredients", "allergy", "allergies",
        "reservation", "reserve", "delivery",
        "discount", "dinner"
    ]

    if any(word in tokens for word in unsupported):
        return "unknown"

    elif any(word in tokens for word in ["open", "opening", "closed", "hours"]):
        return "hours"

    elif any(word in tokens for word in ["pay", "payment", "cash", "card"]):
        return "payment"

    elif any(word in tokens for word in ["takeaway", "takeout"]):
        return "takeaway"

    elif any(word in tokens for word in ["menu", "breakfast", "lunch"]):
        return "menu"

    else:
        return "unknown"

def extract_slots(tokens):

    days = ["monday", "tuesday", "wednesday", "thursday",
            "friday", "saturday", "sunday"]

    meals = ["breakfast", "lunch"]

    day = None
    meal = None

    for token in tokens:
        if token in days:
            day = token

        if token in meals:
            meal = token

    return day, meal

def get_answer(intent, day, meal):

    if intent == "menu":

        if day is None:
            return "Which day do you mean?"

        if day in ["saturday", "sunday"]:
            return "The cafeteria is closed on weekends."

        if meal is None:
            return "Do you mean breakfast or lunch?"

        food = faq["menu"][day][meal]

        return f"{day.capitalize()} {meal}: {food}."

    for rule in faq["rules"]:
        if rule["intent"] == intent:
            return rule["answer"]

    return "Sorry, I do not have that information."

print("Welcome to the Cafeteria FAQ Chatbot!")
print("Type 'exit' to end the conversation.")

while True:

    question = input("\nYou: ")

    if question.lower().strip() == "exit":
        print("Bot: Goodbye!")
        break

    tokens = preprocess(question)
    intent = detect_intent(tokens)
    day, meal = extract_slots(tokens)

    answer = get_answer(intent, day, meal)

    print("Tokens:", tokens)
    print("Intent:", intent)
    print("Day:", day)
    print("Meal:", meal)
    print("Bot:", answer)