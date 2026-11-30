import json


FACTORY_SETTINGS = {"dark_mode": False, "selected_stop": "740000230", "transport_mode": "all"}
VALID_KEYS = ["dark_mode", "selected_stop", "transport_mode"]


def load():
    """
    Loads stored settings from settings.json and creates a global variable current_settings. 
    If no file is found a new one created with the default settings.

    """
    global default_settings, current_settings
    try:
        with open("settings.json", "r") as f:
            settings = json.load(f)
        default_settings = settings
        current_settings = settings.copy
    except (OSError, ValueError):
        with open("settings.json", "w") as f:
            json.dump(FACTORY_SETTINGS, f)
        default_settings = FACTORY_SETTINGS.copy
        current_settings = FACTORY_SETTINGS.copy


def update_settings(current_settings, key, value):
    """
    Updates the current settings with a new value for the specified key.
    """
    if key not in FACTORY_SETTINGS:
        pass
    elif _valid_value(key, value) == False:
        pass
    else:
        current_settings[key] = value


def set_default():
    """
    Sets a new default setting.
    """
    default_settings.clear()
    default_settings.update(current_settings)
    with open("settings.json", "w") as f:
            json.dump(default_settings, f)


def _valid_value(key, value, karlskrona_stops):
    """
    Checks if the provided key-value pair is valid. A dict of all Karlskrona stops is needed (karlskrona_stops)
    """
    if key == "dark_mode":
        return isinstance(value, bool)
    if key == "transport_mode":
        if value not in ["buss", "train", "boat", "all"]:
            return False
        return True
    if key == "selected_stop":
        if value not in karlskrona_stops.value():
                return False
    return False
