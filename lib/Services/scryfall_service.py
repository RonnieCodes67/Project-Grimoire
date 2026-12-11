import requests

def api_request(url, params=None):

    headers = {
        "User-Agent": "MTGCollectionManager/1.0",
        "Accept": "application/json"
    }
    
    response = requests.get(url, headers=headers, params=params, timeout=10)  # Added a timeout for the request
    return response

def get_card_data(card_name):

    response = api_request("https://api.scryfall.com/cards/named", params={"exact": card_name})

    if response.status_code == 200:
        card = response.json()
        return {
            "name": card['name'],
            "set_name": card['set_name'],
            "price_usd": card['prices']['usd'],
            "legality_commander": card['legalities']['commander'] #might not need
        }
    elif response.status_code == 404:
        print(f"Card '{card_name}' not found or does not exist.")
        return None
    else:
        raise Exception(f"An error occurred while fetching the card data. Status Code: {response.status_code}")

def search_card(card_name):

    response = api_request("https://api.scryfall.com/cards/search", params={"q": card_name})

    if response.status_code == 200:
        cards = response.json().get('data', [])
        return [card['name'] for card in cards]
    elif response.status_code == 404:
        print(f"No cards found matching '{card_name}'.")
        return []
    else:
        raise Exception(f"An error occurred while searching for the card. Status Code: {response.status_code}")

def get_card_image(card_name):
    response = api_request("https://api.scryfall.com/cards/named", params={"exact": card_name})

    if response.status_code == 200:
        card = response.json()
        return card['image_uris']['normal']  # Return the normal-sized image URL
    elif response.status_code == 404:
        print(f"Card '{card_name}' not found or does not exist.")
        return None
    else:
        raise Exception(f"An error occurred while fetching the card image. Status Code: {response.status_code}")

def get_card_printings(card_name):
    return card_name

def get_card_price(card_name):
    return card_name

  