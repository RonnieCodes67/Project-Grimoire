import json
from pathlib import Path
import uuid
from . import collection_service

GRIMOIRE_FILE = Path(__file__).resolve().parents[2] / "Data" / "grimoires.json"

def get_grimoire():

    if not GRIMOIRE_FILE.exists():
        return []
    with open(GRIMOIRE_FILE, "r", encoding="utf-8") as file:
        grimoire = json.load(file)

    return grimoire

def save_grimoires(grimoire):

    with open(GRIMOIRE_FILE, "w", encoding="utf-8") as file:
        json.dump(grimoire, file, indent=4)

def create_grimoire(name, description="", cover_image=""):

    grimoire = get_grimoire()
    grimoire_id = str(uuid.uuid4()) # generate a unique ID for the new grimoire

    new_grimoire = {
        "id": grimoire_id,
        "name": name,
        "description": description,
        "cover_image": cover_image,
        "is_favorite": False,
        "cards": []
    }

    grimoire.append(new_grimoire)
    save_grimoires(grimoire)
    return new_grimoire

def rename_grimoire(grimoire_id, new_name):

    if not new_name.strip():
        raise ValueError("Grimoire name cannot be empty.")

    grimoire = get_grimoire()

    for binder in grimoire:
        if binder["id"] == grimoire_id:
            binder["name"] = new_name.strip()
            save_grimoires(grimoire)
            return binder

    raise ValueError(f"Grimoire with ID {grimoire_id} not found.")

def delete_grimoire(grimoire_id):

    grimoire = get_grimoire()

    for binder in grimoire:
        if binder["id"] == grimoire_id:
            grimoire.remove(binder)
            save_grimoires(grimoire)
            return binder
        
    raise ValueError(f"Grimoire with ID {grimoire_id} not found.")
   
def update_grimoire(grimoire_id, new_data):

    allowed_keys = {"name", "description", "cover_image", "is_favorite"}

    if not new_data.keys() <= allowed_keys:
        raise ValueError(f"Invalid keys in new_data. Allowed keys are: {allowed_keys}")

    if "name" in new_data:
        if not isinstance(new_data["name"], str) or not new_data["name"].strip():
            raise ValueError("Grimoire name cannot be empty and must be a string.")

    if "is_favorite" in new_data:
        if not isinstance(new_data["is_favorite"], bool):
            raise ValueError("Favorite status must be a boolean.")

    grimoire = get_grimoire()

    for binder in grimoire:
        if binder["id"] == grimoire_id:
            binder.update(new_data)

            if "name" in new_data:
                binder["name"] = binder["name"].strip()

            save_grimoires(grimoire)
            return binder

    raise ValueError(f"Grimoire with ID {grimoire_id} not found.")

def add_to_favorites(grimoire_id): # add a grimoire to the favorites list
    return update_grimoire(grimoire_id, {"is_favorite": True})

def remove_from_favorites(grimoire_id):
    return update_grimoire(grimoire_id, {"is_favorite": False})

def add_card_to_grimoire(grimoire_id, card_id, finish, quantity=1):

    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Quantity must be a positive integer.")

    collection = collection_service.get_collection()
    grimoire = get_grimoire()

    owned_card = None

    for card in collection:
        if card["id"] == card_id and card["finish"] == finish:
            owned_card = card
            break

    if owned_card is None:
        raise ValueError("Card not found in collection.")

    assigned_quantity = 0

    for binder in grimoire:
        for card in binder["cards"]:
            if card["card_id"] == card_id and card["finish"] == finish:
                assigned_quantity += card["quantity"]

    available_quantity = owned_card["quantity"] - assigned_quantity

    if quantity > available_quantity:
        raise ValueError("Not enough unassigned copies in collection.")

    # Locate the destination Grimoire
    for binder in grimoire:
        if binder["id"] == grimoire_id:

            # Check if the card already exists in the binder
            for card in binder["cards"]:
                if card["card_id"] == card_id and card["finish"] == finish:
                    card["quantity"] += quantity
                    save_grimoires(grimoire)
                    return binder

            # Create a new card entry
            new_card = {
                "card_id": card_id,
                "finish": finish,
                "quantity": quantity
            }

            binder["cards"].append(new_card)
            save_grimoires(grimoire)
            return binder

    raise ValueError(f"Grimoire with ID {grimoire_id} not found.")