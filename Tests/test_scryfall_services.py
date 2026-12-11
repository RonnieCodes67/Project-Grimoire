from lib.Services.scryfall_service import (
    get_card_data, 
    search_card, 
    get_card_image
)

def test_get_card_data():

    card_name = "Sol Ring"
    card = get_card_data(card_name)
    assert card is not None, f"Card '{card_name}' should exist."
    assert 'name' in card, "Card data should contain 'name'."
    assert 'set_name' in card, "Card data should contain 'set_name'."
    assert 'price_usd' in card, "Card data should contain 'price_usd'."
    assert 'legality_commander' in card, "Card data should contain 'legality_commander'."

def test_search_card():

    card_name = "Lightning"
    card_list = search_card(card_name)
    assert isinstance(card_list, list), "Search result should be a list."
    assert all(isinstance(name, str) for name in card_list), "All items in the search result should be strings."

def test_get_card_image():

    card_name = "Black Lotus"
    image_url = get_card_image(card_name)
    assert image_url is not None, f"Image URL for '{card_name}' should not be None."
    assert image_url.startswith("http"), "Image URL should start with 'http'."
