import webbrowser
from Services.scryfall_service import (
    get_card_data, 
    search_card, 
    get_card_image
    )

card_name = input("Enter the card name: ")

card = get_card_data(card_name)
card_list = search_card(card_name)
card_image = get_card_image(card_name)

# if card is not None:
#     print(f"Card Name: {card['name']}")
#     print(f"Set Name: {card['set_name']}")
#     print(f"Card Price: ${card['price_usd']}")
#     print(f"Commander Legality: {card['legality_commander']}")

# if card_list:
#     print(f"Cards matching '{card_name}':")
#     for name in card_list:
#         print(f"- {name}")

if card_image is not None:
    webbrowser.open(card_image)