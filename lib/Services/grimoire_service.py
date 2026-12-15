import json
from pathlib import Path

GRIMOIRE_FILE = Path(__file__).resolve().parents[2] / "Data" / "grimoires.json"

def get_grimoire():

    if not GRIMOIRE_FILE.exists():
        return []
    with open(GRIMOIRE_FILE, "r", encoding="utf-8") as file:
        grimoire = json.load(file)

    return grimoire

def save_grimoires():
    raise NotImplementedError("This function is not implemented yet.")
    

def create_grimoire():
    raise NotImplementedError("This function is not implemented yet.")

def rename_grimoire(new_name):
    raise NotImplementedError("This function is not implemented yet.")

def delete_grimoire():
    raise NotImplementedError("This function is not implemented yet.")

def update_grimoire(new_data):
    raise NotImplementedError("This function is not implemented yet.")

def add_to_favorites(grimoire):
    raise NotImplementedError("This function is not implemented yet.")

def remove_from_favorites(grimoire):
    raise NotImplementedError("This function is not implemented yet.")  