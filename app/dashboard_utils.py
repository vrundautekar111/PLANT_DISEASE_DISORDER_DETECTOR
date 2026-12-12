
PLANT_IMAGES = {
    "hero": (
        "https://images.unsplash.com/photo-1501004318641-b39e6451bec6"
        "?auto=format&fit=crop&w=1200&q=85"
    ),
    "leaves": (
        "https://images.unsplash.com/photo-1497250681960-ef046c08a56e"
        "?auto=format&fit=crop&w=900&q=85"
    ),
    "garden": (
        "https://images.unsplash.com/photo-1416879595882-3373a0480b5b"
        "?auto=format&fit=crop&w=900&q=85"
    ),
    "healthy": (
        "https://images.unsplash.com/photo-1500382017468-9049fed747ef"
        "?auto=format&fit=crop&w=900&q=85"
    )
}


def get_plant_image(name):
    return PLANT_IMAGES.get(name, PLANT_IMAGES["leaves"])


def format_disease_name(name):
    return name.replace("___", " - ").replace("_", " ").title()
