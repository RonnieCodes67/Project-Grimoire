from Services.scryfall_service import get_card_data

card_name = input("Enter the card name: ")

card = get_card_data(card_name)

if card is not None:
    print(f"Card Name: {card['name']}")
    print(f"Set Name: {card['set_name']}")
    print(f"Card Price: ${card['price_usd']}")
    print(f"Commander Legality: {card['legality_commander']}")
