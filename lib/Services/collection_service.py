import json
from pathlib import Path

COLLECTION_FILE = Path(__file__).resolve().parents[2] / "Data" / "collection.json"


def get_collection():

    if not COLLECTION_FILE.exists():
        return []

    with open(COLLECTION_FILE, "r", encoding="utf-8") as file:
        collection = json.load(file)

    return collection


def save_collection(collection):

    with open(COLLECTION_FILE, "w", encoding="utf-8") as file:
        json.dump(collection, file, indent=4)


def add_to_collection(card_data, finish, quantity=1):

    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Quantity must be a positive integer.")

    collection = get_collection()

    for card in collection:

        if card["id"] == card_data["id"] and card["finish"] == finish:

            card["quantity"] += quantity

            save_collection(collection)

            return card

    card = card_data.copy()

    card["finish"] = finish
    card["quantity"] = quantity

    collection.append(card)

    save_collection(collection)

    return card


def remove_from_collection(card_id, finish):

    collection = get_collection()

    for card in collection:

        if card["id"] == card_id and card["finish"] == finish:

            collection.remove(card)

            save_collection(collection)

            return True

    return False


def update_card_quantity(card_id, finish, quantity):

    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Quantity must be a positive integer.")

    collection = get_collection()

    for card in collection:

        if card["id"] == card_id and card["finish"] == finish:

            card["quantity"] = quantity

            save_collection(collection)

            return True

    return False