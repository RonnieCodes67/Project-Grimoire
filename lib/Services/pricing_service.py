from . import collection_service
from . import grimoire_service
from . import scryfall_service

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

def calculate_price_difference(old_price, new_price):

    if old_price is None or new_price is None:
        return None, None

    old_price = float(old_price)
    new_price = float(new_price)

    price_diff = new_price - old_price

    if old_price == 0:
        return round(price_diff, 2), None

    percentage = (price_diff / old_price) * 100

    return round(price_diff, 2), round(percentage, 2)

def get_card_price_change(card_id, finish):

    collection = collection_service.get_collection()

    for card in collection:

        if card["id"] == card_id and card["finish"] == finish:

            old_price = card["price_usd"]

            new_price = scryfall_service.get_card_price(
                card["set"],
                card["collector_number"],
                card["finish"]
            )

            if new_price is None:
                return None, None

            price_diff, percentage = calculate_price_difference(
                old_price, new_price
            )

            if old_price != new_price:
                card["price_usd"] = new_price
                collection_service.save_collection(collection)

            return price_diff, percentage

    raise ValueError("Card not found in collection.")