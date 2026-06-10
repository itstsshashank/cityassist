def detect_intent(query):
    q = query.lower().strip()

    food = ["cafe", "cafes", "coffee", "restaurant", "restaurants", "food", "dosa", "biryani", "lunch", "dinner", "snack", "hotel", "eat"]
    doctor = ["doctor", "doctors", "clinic", "clinics", "hospital", "dentist", "pharmacy", "medical", "dermatologist"]
    health = ["fever", "cough", "cold", "headache", "stomach", "vomit", "diarrhea", "rash", "allergy", "tooth", "skin", "pain", "sick"]
    fun = ["fun", "chill", "park", "mall", "movie", "cinema", "museum", "places", "activity", "activities", "hangout"]
    indoor = ["indoor", "rain", "rainy", "library"]

    if any(w in q for w in food):
        return "food"
    if any(w in q for w in doctor):
        return "doctor"
    if any(w in q for w in health):
        return "health"
    if any(w in q for w in indoor):
        return "indoor"
    if any(w in q for w in fun):
        return "fun"
    return "mixed"

def place_mode(intent, query, weather=None):
    if intent == "food":
        return "food"
    if intent in ["doctor", "health"]:
        return "medical"
    if intent == "indoor":
        return "indoor"
    if intent == "fun":
        if weather and weather.get("rainy"):
            return "indoor"
        return "fun"
    return "mixed"
