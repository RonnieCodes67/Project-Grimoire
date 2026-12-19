import pytest

from lib.Services import pricing_service
from lib.Services import collection_service
from lib.Services import grimoire_service
from lib.Services import scryfall_service


# ==============================
# FIXTURES
# ==============================

@pytest.fixture
def test_files(tmp_path, monkeypatch):

    collection_file = tmp_path / "collection.json"
    grimoire_file = tmp_path / "grimoires.json"

    monkeypatch.setattr(
        collection_service, "COLLECTION_FILE", collection_file
    )

    monkeypatch.setattr(
        grimoire_service, "GRIMOIRE_FILE", grimoire_file
    )

    return collection_file, grimoire_file


@pytest.fixture
def sample_card(test_files):

    card_data = {
        "id": "test-card-001",
        "name": "Sol Ring",
        "set_name": "Commander Masters",
        "set": "cmm",
        "collector_number": "396",
        "rarity": "uncommon",
        "price_usd": "10.00",
        "legality_commander": "legal"
    }

    return collection_service.add_to_collection(
        card_data, "nonfoil", 3
    )


@pytest.fixture
def sample_grimoire(test_files, sample_card):

    grimoire = grimoire_service.create_grimoire(
        name="Test Grimoire"
    )

    grimoire_service.add_card_to_grimoire(
        grimoire["id"],
        sample_card["id"],
        sample_card["finish"],
        2
    )

    return grimoire


# ==============================
# COLLECTION VALUE TESTS
# ==============================

def test_empty_collection_value(test_files):

    assert pricing_service.calculate_collection_value() == 0


def test_calculate_collection_value(sample_card):

    assert pricing_service.calculate_collection_value() == 30.00


def test_collection_multiple_cards(sample_card):

    collection_service.add_to_collection(
        {
            "id": "test-card-002",
            "name": "Counterspell",
            "price_usd": "5.50"
        },
        "nonfoil",
        2
    )

    assert pricing_service.calculate_collection_value() == 41.00


def test_collection_missing_price(sample_card):

    collection_service.add_to_collection(
        {
            "id": "test-card-002",
            "name": "Counterspell",
            "price_usd": None
        },
        "nonfoil",
        2
    )

    assert pricing_service.calculate_collection_value() == 30.00


def test_collection_value_rounding(sample_card):

    collection = collection_service.get_collection()
    collection[0]["price_usd"] = "0.33"

    collection_service.save_collection(collection)

    assert pricing_service.calculate_collection_value() == 0.99


# ==============================
# GRIMOIRE VALUE TESTS
# ==============================

def test_calculate_grimoire_value(sample_grimoire):

    value = pricing_service.calculate_grimoire_value(
        sample_grimoire["id"]
    )

    assert value == 20.00


def test_empty_grimoire_value(test_files):

    grimoire = grimoire_service.create_grimoire(
        name="Empty Grimoire"
    )

    assert pricing_service.calculate_grimoire_value(
        grimoire["id"]
    ) == 0


def test_invalid_grimoire_id(test_files):

    with pytest.raises(ValueError, match="not found"):

        pricing_service.calculate_grimoire_value(
            "invalid-grimoire-id"
        )


def test_grimoire_missing_price(sample_grimoire):

    collection = collection_service.get_collection()
    collection[0]["price_usd"] = None

    collection_service.save_collection(collection)

    assert pricing_service.calculate_grimoire_value(
        sample_grimoire["id"]
    ) == 0


def test_grimoire_different_finishes(
    sample_card, sample_grimoire
):

    foil_card = sample_card.copy()
    foil_card["price_usd"] = "25.00"

    collection_service.add_to_collection(
        foil_card, "foil", 1
    )

    grimoire_service.add_card_to_grimoire(
        sample_grimoire["id"],
        sample_card["id"],
        "foil",
        1
    )

    assert pricing_service.calculate_grimoire_value(
        sample_grimoire["id"]
    ) == 45.00


def test_grimoire_missing_collection_card(
    sample_card, sample_grimoire
):

    collection_service.remove_from_collection(
        sample_card["id"],
        sample_card["finish"]
    )

    assert pricing_service.calculate_grimoire_value(
        sample_grimoire["id"]
    ) == 0


# ==============================
# PRICE DIFFERENCE TESTS
# ==============================

@pytest.mark.parametrize(
    "old_price, new_price, expected",
    [
        ("50.00", "65.00", (15.0, 30.0)),
        ("50.00", "35.00", (-15.0, -30.0)),
        ("50.00", "50.00", (0.0, 0.0)),
        (None, "65.00", (None, None)),
        ("50.00", None, (None, None)),
        (None, None, (None, None)),
        ("0.00", "65.00", (65.0, None)),
        ("0.00", "0.00", (0.0, None)),
        ("50.00", "0.00", (-50.0, -100.0)),
        ("3.00", "4.00", (1.0, 33.33)),
        (50, 65, (15.0, 30.0))
    ]
)
def test_calculate_price_difference(
    old_price, new_price, expected
):

    result = pricing_service.calculate_price_difference(
        old_price, new_price
    )

    assert result == expected


# ==============================
# PRICE UPDATE TESTS
# ==============================

@pytest.mark.parametrize(
    "new_price, expected",
    [
        ("15.00", (5.0, 50.0)),
        ("5.00", (-5.0, -50.0)),
        ("10.00", (0.0, 0.0))
    ]
)
def test_get_card_price_change(
    sample_card, monkeypatch, new_price, expected
):

    monkeypatch.setattr(
        scryfall_service,
        "get_card_price",
        lambda *args: new_price
    )

    result = pricing_service.get_card_price_change(
        sample_card["id"],
        sample_card["finish"]
    )

    assert result == expected

    collection = collection_service.get_collection()

    assert collection[0]["price_usd"] == new_price


def test_unavailable_new_price(sample_card, monkeypatch):

    monkeypatch.setattr(
        scryfall_service,
        "get_card_price",
        lambda *args: None
    )

    result = pricing_service.get_card_price_change(
        sample_card["id"],
        sample_card["finish"]
    )

    assert result == (None, None)

    collection = collection_service.get_collection()

    assert collection[0]["price_usd"] == "10.00"


def test_unavailable_old_price(sample_card, monkeypatch):

    collection = collection_service.get_collection()
    collection[0]["price_usd"] = None

    collection_service.save_collection(collection)

    monkeypatch.setattr(
        scryfall_service,
        "get_card_price",
        lambda *args: "15.00"
    )

    result = pricing_service.get_card_price_change(
        sample_card["id"],
        sample_card["finish"]
    )

    assert result == (None, None)

    collection = collection_service.get_collection()

    assert collection[0]["price_usd"] == "15.00"


def test_invalid_card_id(sample_card):

    with pytest.raises(ValueError, match="not found"):

        pricing_service.get_card_price_change(
            "invalid-card-id", "nonfoil"
        )


def test_invalid_card_finish(sample_card):

    with pytest.raises(ValueError, match="not found"):

        pricing_service.get_card_price_change(
            sample_card["id"], "foil"
        )


def test_correct_printing_requested(sample_card, monkeypatch):

    def mock_get_card_price(
        set_code, collector_number, finish
    ):

        assert set_code == "cmm"
        assert collector_number == "396"
        assert finish == "nonfoil"

        return "15.00"

    monkeypatch.setattr(
        scryfall_service,
        "get_card_price",
        mock_get_card_price
    )

    assert pricing_service.get_card_price_change(
        sample_card["id"], sample_card["finish"]
    ) == (5.0, 50.0)


def test_unchanged_price_does_not_save(
    sample_card, monkeypatch
):

    monkeypatch.setattr(
        scryfall_service,
        "get_card_price",
        lambda *args: "10.00"
    )

    def unexpected_save(collection):

        pytest.fail("Unchanged price should not be saved.")

    monkeypatch.setattr(
        collection_service,
        "save_collection",
        unexpected_save
    )

    assert pricing_service.get_card_price_change(
        sample_card["id"], sample_card["finish"]
    ) == (0.0, 0.0)


def test_price_update_preserves_other_cards(
    sample_card, monkeypatch
):

    collection_service.add_to_collection(
        {
            "id": "test-card-002",
            "name": "Counterspell",
            "price_usd": "5.00"
        },
        "nonfoil",
        2
    )

    monkeypatch.setattr(
        scryfall_service,
        "get_card_price",
        lambda *args: "15.00"
    )

    pricing_service.get_card_price_change(
        sample_card["id"],
        sample_card["finish"]
    )

    collection = collection_service.get_collection()

    assert collection[0]["price_usd"] == "15.00"
    assert collection[0]["quantity"] == 3
    assert collection[1]["price_usd"] == "5.00"
    assert collection[1]["quantity"] == 2


def test_price_refresh_twice(sample_card, monkeypatch):

    monkeypatch.setattr(
        scryfall_service,
        "get_card_price",
        lambda *args: "15.00"
    )

    first_refresh = pricing_service.get_card_price_change(
        sample_card["id"], sample_card["finish"]
    )

    second_refresh = pricing_service.get_card_price_change(
        sample_card["id"], sample_card["finish"]
    )

    assert first_refresh == (5.0, 50.0)
    assert second_refresh == (0.0, 0.0)


# ==============================
# SERVICE INTEGRATION TESTS
# ==============================

def test_price_update_changes_collection_value(
    sample_card, monkeypatch
):

    assert pricing_service.calculate_collection_value() == 30.00

    monkeypatch.setattr(
        scryfall_service,
        "get_card_price",
        lambda *args: "15.00"
    )

    pricing_service.get_card_price_change(
        sample_card["id"],
        sample_card["finish"]
    )

    assert pricing_service.calculate_collection_value() == 45.00


def test_price_update_changes_grimoire_value(
    sample_card, sample_grimoire, monkeypatch
):

    assert pricing_service.calculate_grimoire_value(
        sample_grimoire["id"]
    ) == 20.00

    monkeypatch.setattr(
        scryfall_service,
        "get_card_price",
        lambda *args: "15.00"
    )

    pricing_service.get_card_price_change(
        sample_card["id"],
        sample_card["finish"]
    )

    assert pricing_service.calculate_grimoire_value(
        sample_grimoire["id"]
    ) == 30.00