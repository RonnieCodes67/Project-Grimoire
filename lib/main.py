import webbrowser
from Services.scryfall_service import (
    get_card_data, 
    search_card, 
    get_card_image,
    get_card_printings,
    get_card_price
    )

# from Services import pricing_service

# total = pricing_service.calculate_collection_value()

# print(f"Total Collection Value: ${total:.2f}")

# from Services import grimoire_service as grimoire

# updated_grimoire = grimoire.update_grimoire(
#     "af58487a-f2ce-4b67-b519-8c5330109235",
#     {
#         "name": "Commander Grimoire",
#         "description": "My favorite Commander cards",
#         "cover_image": "Design/Assets/Black Grimoire.png",
#         "is_favorite": True
#     }
# )

# from Services import grimoire_service as grimoire

# deleted_grimoire = grimoire.delete_grimoire(
#     "3141d368-6d3b-4656-87df-104b011354ff"
# )

# print("Deleted Grimoire:")
# print(deleted_grimoire)

# print("\nRemaining Grimoires:")
# print(grimoire.get_grimoire())

# from Services import grimoire_service as grimoire

# renamed_grimoire = grimoire.rename_grimoire(
#     "3141d368-6d3b-4656-87df-104b011354ff",
#     "penis HAHAHAHAHA"
# )

# print(renamed_grimoire)

# from Services import grimoire_service as grimoire

# new_grimoire = grimoire.create_grimoire(
#     "Blue Grimoire",
#     "My collection of blue cards",
#     "Design/Assets/Blue Grimoire.png"
# )

# print(new_grimoire)

# from Services.scryfall_service import get_card_data
# from Services.collection_service import add_to_collection, get_collection

# card = get_card_data("Sol Ring")

# if card is not None:
#     add_to_collection(card, "nonfoil", 1)
#     print(get_collection())

# card_name = input("Enter the card name: ")

# card = get_card_data(card_name)
# card_list = search_card(card_name)
# card_image = get_card_image(card_name)
# card_printings = get_card_printings(card_name)

# if card is not None:
#     print(f"Card Name: {card['name']}")
#     print(f"Set Name: {card['set_name']}")
#     print(f"Card Price: ${card['price_usd']}")
#     print(f"Commander Legality: {card['legality_commander']}")

# if card_list:
#     print(f"Cards matching '{card_name}':")
#     for name in card_list:
#         print(f"- {name}")

# if card_image is not None:
#     webbrowser.open(card_image)


# if card_printings is not None:
#     for printing in card_printings:
#         print(f"Set Name: {printing['set_name']}, Set: {printing['set']}, Collector Number: {printing['collector_number']}")

# card_price = get_card_price("fra", "415", "foil") # finish can be "nonfoil", "foil", or "etched"
# if card_price is not None:
#     print(f"Price: ${card_price}")

# cards = [
#     ("Sol Ring", "cmm", "396", "nonfoil"),
#     ("Counterspell", "mh2", "267", "foil"),
#     ("Counterspell", "mh2", "267", "etched"),
#     ("The Theorist, Jace Beleren", "fra", "415", "foil"),
#     ("Lightning Bolt", "lea", "161", "nonfoil"),
#     ("Lightning Bolt", "lea", "161", "foil")
# ]

# for name, set_code, collector_number, finish in cards:
#     price = get_card_price(set_code, collector_number, finish)
#     print(f"{name} ({finish}): ${price}" if price is not None
#           else f"{name} ({finish}): Price unavailable")
