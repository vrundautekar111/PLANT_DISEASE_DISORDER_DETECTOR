
DISEASE_DATABASE = {
    "Early_blight": {
        "type": "Fungal disease",
        "description": (
            "Early blight commonly produces brown lesions, "
            "sometimes with concentric rings."
        ),
        "symptoms": [
            "Brown leaf spots",
            "Concentric ring patterns",
            "Yellowing around lesions"
        ],
        "treatment": [
            "Remove severely affected leaves using clean tools.",
            "Avoid prolonged leaf wetness.",
            "Improve spacing and air circulation.",
            "Seek local agricultural guidance for suitable fungicides."
        ],
        "prevention": [
            "Rotate crops where appropriate.",
            "Use healthy planting material.",
            "Monitor leaves regularly."
        ]
    },

    "Late_blight": {
        "type": "Fungal-like disease",
        "description": (
            "Late blight can cause rapidly expanding dark lesions "
            "under favorable environmental conditions."
        ),
        "symptoms": [
            "Dark water-soaked patches",
            "Leaf tissue browning",
            "Rapid symptom development"
        ],
        "treatment": [
            "Separate affected plants where practical.",
            "Remove infected plant material safely.",
            "Avoid overhead irrigation.",
            "Consult an agricultural specialist promptly."
        ],
        "prevention": [
            "Monitor during humid weather.",
            "Use healthy planting material.",
            "Maintain good air circulation."
        ]
    },

    "Bacterial_spot": {
        "type": "Bacterial disease",
        "description": "Bacterial spot can cause small dark lesions on leaves.",
        "symptoms": [
            "Small dark spots",
            "Possible yellow halos",
            "Leaf damage"
        ],
        "treatment": [
            "Avoid handling wet foliage.",
            "Clean tools between plants.",
            "Remove badly affected material.",
            "Seek confirmation before applying treatments."
        ],
        "prevention": [
            "Use disease-free seeds and seedlings.",
            "Avoid splashing water between plants.",
            "Maintain field sanitation."
        ]
    },

    "healthy": {
        "type": "Healthy classification",
        "description": "The model classified this leaf as healthy.",
        "symptoms": [
            "No supported disease pattern detected."
        ],
        "treatment": [
            "No disease-specific treatment indicated by this result."
        ],
        "prevention": [
            "Maintain balanced watering.",
            "Monitor plant growth.",
            "Inspect leaves regularly."
        ]
    },

    "Nitrogen_deficiency": {
        "type": "Nutrient disorder",
        "description": "Nitrogen deficiency can cause yellowing, especially on older leaves.",
        "symptoms": [
            "Pale or yellow older leaves",
            "Reduced plant growth"
        ],
        "treatment": [
            "Test the soil before applying fertilizer.",
            "Check the crop's nutrient requirements."
        ],
        "prevention": [
            "Maintain a balanced soil nutrient plan.",
            "Monitor crop growth."
        ]
    },

    "Water_stress": {
        "type": "Environmental disorder",
        "description": "Water stress may cause wilting, curling or drying.",
        "symptoms": [
            "Wilting",
            "Leaf curling",
            "Dry leaf edges"
        ],
        "treatment": [
            "Check soil moisture.",
            "Inspect drainage.",
            "Adjust irrigation according to crop requirements."
        ],
        "prevention": [
            "Maintain consistent irrigation.",
            "Monitor soil moisture."
        ]
    }
}


def get_recommendations(label):

    normalized = label.split("___")[-1].lower()

    for key, data in DISEASE_DATABASE.items():
        if key.lower() in normalized:
            return data

    return {
        "type": "Unrecognized condition",
        "description": "No specific information is configured for this class.",
        "symptoms": ["Refer to the model's predicted class."],
        "treatment": [
            "Do not apply treatment based only on this prediction.",
            "Seek agricultural expert confirmation."
        ],
        "prevention": [
            "Monitor the plant.",
            "Maintain good crop hygiene."
        ]
    }
