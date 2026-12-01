import json

try:
    with open("Karlskrona.json", "r") as f:
        KARLSKRONA_JSON = json.load(f)
except (OSError, ValueError) as e:
    print(f"Karlskrona.json failed to load due to: {e}, using fallback data")
    KARLSKRONA_JSON = {
        "Campus Grasvik": "740032188",
        "Karlskrona centralstation": "740000230",
        "Bergasa station": "740001537",
        "Bergasa centrum": "740031781",
        "Sparre": "740031816",
        "Annebo": "740031796"
    }

TRANSPORT_TYPES = ("ALL", "BUS", "TRAIN", "BOAT")

MAX_RESULTS = 5

FACTORY_SETTINGS = {
    "dark_mode": False,
    "selected_stop": "Karlskrona centralstation",
    "transport_mode": "ALL"
    }

CHAR_MAP = {
    "å": "a", "ä": "a", "ö": "o",
    "ø": "o", "Å": "A", "Ä": "A",
    "Ö": "O", "Ø": "O", "Æ": "AE"
}
