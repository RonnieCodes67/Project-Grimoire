import requests

def get_card_data(card_name):
    url = "https://api.scryfall.com/cards/named"
    params = {"exact": card_name}

    headers = {
        "User-Agent": "MTGCollectionManager/1.0",
        "Accept": "application/json"
    }

    response = requests.get(url, headers=headers, params=params, timeout=10)  # Added a timeout for the request

    if response.status_code == 200:
        card = response.json()
        return {
            "name": card['name'],
            "set_name": card['set_name'],
            "price_usd": card['prices']['usd'],
            "legality_commander": card['legalities']['commander']
        }
    elif response.status_code == 404:
        print(f"Card '{card_name}' not found or does not exist.")
        return None
    else:
        raise Exception(f"An error occurred while fetching the card data. Status Code: {response.status_code}")