import json


DEFAULT_SETTINGS = {"dark_mode": False, "selected_stop": "740000230", "transport_mode": "all"}
VALID_KEYS = ["dark_mode", "selected_stop", "transport_mode"]


def load():
    """
    Loads stored settings from settings.json and creates a global variable current_settings. 
    If no file is found a new one created with the default settings.

    """
    try:
        with open("settings.json", "r") as f:
            settings = json.load(f)
            global current_settings
            current_settings = settings
    except (OSError, ValueError):
        with open("settings.json", "w") as f:
            json.dump(DEFAULT_SETTINGS, f)


def update_settings(current_settings, key, value):
    """
    Updates the current settings with a new value for the specified key.
    """
    if key not in DEFAULT_SETTINGS:
        pass
    elif _valid_key(key, value) == False:
        pass
    else:
        current_settings[key] = value


def _valid_key(key, value):
    """
    Checks if the provided key-value pair is valid.
    """
    if key == "dark_mode":
        if value not in [True, False]:
            return False
    elif key == "transport_mode":
        if value not in ["buss", "train", "boat", "all"]:
            return False
    elif key == "selected_stop":
        pass
    else:
        return True
