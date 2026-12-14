from lib.Services.scryfall_service import (
    get_card_data, 
    search_card, 
    get_card_image,
    get_card_printings,
    get_card_price
)

def test_get_card_data():

    card_name = "Sol Ring"
    card = get_card_data(card_name)
    assert card['name'] == card_name
    assert card is not None, f"Card '{card_name}' should exist."
    assert 'name' in card, "Card data should contain 'name'."
    assert 'set_name' in card, "Card data should contain 'set_name'."
    assert 'price_usd' in card, "Card data should contain 'price_usd'."
    assert 'legality_commander' in card, "Card data should contain 'legality_commander'."
    assert 'rarity' in card, "Card data should contain 'rarity'."
    assert 'set' in card, "Card data should contain 'set'."
    assert 'collector_number' in card, "Card data should contain 'collector_number'."
    assert 'id' in card, "Card data should contain 'id'."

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

def test_get_card_printings():
    card_name = "Counterspell"
    printings = get_card_printings(card_name)

    assert isinstance(printings, list)
    assert len(printings) > 1

    for printing in printings:
        assert isinstance(printing, dict)
        assert "set_name" in printing
        assert "set" in printing
        assert "collector_number" in printing

def test_get_card_price():
    set_code = "fra"
    collector_number = "415"
    finish = "foil"

    price = get_card_price(set_code, collector_number, finish)
    assert price is not None, "Price should not be None."
    assert float(price) > 0, "Price should be greater than zero."

