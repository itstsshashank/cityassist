def health_response(query):
    q = query.lower()

    result = {
        "category": "General health concern",
        "doctor": "General Physician",
        "care": [
            "Rest and monitor symptoms.",
            "Drink enough water.",
            "Track how long symptoms last and whether they worsen."
        ],
        "nutrition": [
            "Prefer simple food if appetite is low.",
            "Stay hydrated.",
            "Avoid skipping meals if possible."
        ],
        "warnings": [
            "Breathing difficulty",
            "Chest pain",
            "Fainting or confusion",
            "Very high or long-lasting fever",
            "Symptoms worsening quickly"
        ],
    }

    if any(w in q for w in ["fever", "cough", "cold", "throat"]):
        result.update({
            "category": "Fever/cough/cold related concern",
            "doctor": "General Physician",
            "care": [
                "Rest and monitor temperature.",
                "Avoid close contact if cough/cold symptoms are present.",
                "Consult a doctor if fever continues or breathing feels difficult."
            ],
            "nutrition": [
                "Warm fluids may feel soothing.",
                "Prefer light meals.",
                "Stay hydrated."
            ],
        })
    elif any(w in q for w in ["stomach", "vomit", "diarrhea"]):
        result.update({
            "category": "Stomach/digestion related concern",
            "doctor": "General Physician or Gastroenterologist",
            "care": [
                "Focus on hydration.",
                "Avoid oily or spicy food temporarily.",
                "Seek medical help if pain is severe or dehydration signs appear."
            ],
            "nutrition": [
                "Plain rice, curd rice, banana, toast, or light food may be easier.",
                "Sip water slowly.",
                "Avoid unsafe outside food until better."
            ],
        })
    elif any(w in q for w in ["skin", "rash", "allergy", "pimple"]):
        result.update({
            "category": "Skin/allergy related concern",
            "doctor": "Dermatologist",
            "care": [
                "Avoid scratching or applying unknown products.",
                "Note any new food/product/environment exposure.",
                "Consult dermatologist if spreading, painful or persistent."
            ],
            "nutrition": [
                "Stay hydrated.",
                "Keep meals balanced.",
                "Avoid foods that personally trigger allergy."
            ],
        })
    elif any(w in q for w in ["tooth", "teeth", "gum", "dental"]):
        result.update({
            "category": "Dental concern",
            "doctor": "Dentist",
            "care": [
                "Maintain oral hygiene.",
                "Avoid very cold or sugary food if pain increases.",
                "Visit dentist for tooth pain, swelling or bleeding."
            ],
            "nutrition": [
                "Prefer soft food if chewing hurts.",
                "Avoid sticky sugary snacks.",
                "Drink water after meals."
            ],
        })

    return result
