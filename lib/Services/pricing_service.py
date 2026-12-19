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

    for binder in grimoire:

        if binder["id"] == grimoire_id:

            for card in binder["cards"]:

                for owned_card in collection:
                    if (
                        card["card_id"] == owned_card["id"]
                        and card["finish"] == owned_card["finish"]
                    ):
                        quantity = card["quantity"]
                        price = owned_card["price_usd"]

                        if price is not None:
                            total_val += quantity * float(price)

                        break

            return round(total_val, 2)

    raise ValueError(f"Grimoire with ID {grimoire_id} not found.")

def get_card_price_change(card_name):
    raise NotImplementedError
    
def calculate_price_difference(old_price, new_price):
    raise NotImplementedError
    