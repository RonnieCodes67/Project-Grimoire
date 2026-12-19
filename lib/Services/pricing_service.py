from . import collection_service
from . import grimoire_service

def calculate_collection_value():

    collection = collection_service.get_collection()
    total_val = 0 

    for card in collection:
        quantity = card["quantity"]
        price = card["price_usd"]

        if price is None:
            continue

        total_val += quantity * float(price)

    return round(total_val, 2)

def calculate_grimoire_value(grimoire_id):

    grimoire = grimoire_service.get_grimoire()
    collection = collection_service.get_collection()
    total_val = 0

    price_lookup = {
        (card["id"], card["finish"]): card["price_usd"]
        for card in collection
    }

    for binder in grimoire:

        if binder["id"] == grimoire_id:

            for card in binder["cards"]:

                key = (card["card_id"], card["finish"])
                price = price_lookup.get(key)

                if price is not None:
                    total_val += card["quantity"] * float(price)

            return round(total_val, 2)

    raise ValueError(f"Grimoire with ID {grimoire_id} not found.")

def get_card_price_change(card_name):
    raise NotImplementedError
    
def calculate_price_difference(old_price, new_price):
    raise NotImplementedError
    