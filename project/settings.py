import json
from config import KARLSKRONA_JSON, TRANSPORT_TYPES, FACTORY_SETTINGS


def load():
    """
    Loads stored settings from settings.json and creates a global variable current_settings. 
    If no file is found a new one created with the default settings.
    """
    try:
        with open("settings.json", "r") as f:
            settings: dict = json.load(f)
        if is_valid(settings):
            return settings
    except (OSError, ValueError):
        pass
    settings = FACTORY_SETTINGS.copy()
    save(settings)
    return settings


def save(current_settings):                         ### needs VALUECHECKING
    """
        Sets current settings to default settings.
    """
    if not is_valid(current_settings):
        return False
    try:
        with open("settings.json", "w") as f:
            json.dump(current_settings, f)
        return True
    except (OSError):
        return False


def is_valid(settings):
    """
        Checks if the current settings are valid
    """
    return (
        isinstance(settings, dict)
        and set(settings) == set(FACTORY_SETTINGS)
        and isinstance(settings["dark_mode"], bool)
        and settings["transport_mode"] in TRANSPORT_TYPES
        and settings["selected_stop"] in KARLSKRONA_JSON)


# def update_settings(current_settings, key, value):                  # dead code: replaced with save() 
#     """
#     Updates the current settings with a new value for the specified key.
#     """
#     if key not in FACTORY_SETTINGS:
#         return False
#     elif _valid_value(key, value) == False:
#         return False
#     else:
#         current_settings[key] = value


# def set_default():                                                  # dead code: replaced with save() 
#     """
#     Sets a new default setting.
#     """
#     default_settings.clear()
#     default_settings.update(current_settings)
#     with open("settings.json", "w") as f:
#             json.dump(default_settings, f)


# def _valid_value(key, value, karlskrona_stops):
#     """
#     Checks if the provided key-value pair is valid. A dict of all Karlskrona stops is needed (karlskrona_stops)
#     """
#     valid = []
#     if key == "dark_mode":
#         valid.append(isinstance(value, bool))
#     if key == "transport_mode":
#         if value not in ["BUSS", "TRAIN", "BOAT", "ALL"]:
#             return False
#         return True
#     if key == "selected_stop":
#         if value not in karlskrona_stops.value():
#             return False
#         return True

