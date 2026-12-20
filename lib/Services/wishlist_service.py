import json
from pathlib import Path

WISHLIST_FILE = Path(__file__).resolve().parents[2] / "Data" / "wishlist.json"

def get_wishlist():

    if not WISHLIST_FILE.exists():
            return []
    
    with open(WISHLIST_FILE, "r", encoding="utf-8") as file:
        collection = json.load(file)
    
    return collection

def save_wishlist(wishlist):

    with open(WISHLIST_FILE, "w", encoding="utf-8") as file:
        json.dump(wishlist, file, indent=4)

def add_to_wishlist(card_data, finish, quantity=1):
    
    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Quantity must be a positive integer.")

    wishlist = get_wishlist()

    for card in wishlist:

        if card["id"] == card_data["id"] and card["finish"] == finish:

            card["quantity"] += quantity

            save_wishlist(wishlist)

            return card

    card = card_data.copy()

    card["finish"] = finish
    card["quantity"] = quantity

    wishlist.append(card)

    save_wishlist(wishlist)

    return card

def remove_from_wishlist(card_id, finish):

    wishlist = get_wishlist()

    for card in wishlist:

        if card["id"] == card_id and card["finish"] == finish:

            wishlist.remove(card)

            save_wishlist(wishlist)

            return True
        
    return False

def update_wishlist_entry(card_id, finish, quantity):

    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Quantity must be a positive integer.")

    wishlist = get_wishlist()

    for card in wishlist:

        if card["id"] == card_id and card["finish"] == finish:

            card["quantity"] = quantity

            save_wishlist(wishlist)

            return True

    return False