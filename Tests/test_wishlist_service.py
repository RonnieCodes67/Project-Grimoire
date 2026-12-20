import pytest

from lib.Services import wishlist_service


# ==============================
# FIXTURES
# ==============================

@pytest.fixture
def test_file(tmp_path, monkeypatch):

    wishlist_file = tmp_path / "wishlist.json"

    monkeypatch.setattr(
        wishlist_service, "WISHLIST_FILE", wishlist_file
    )

    return wishlist_file


@pytest.fixture
def sample_card(test_file):

    return {
        "id": "test-card-001",
        "name": "Rhystic Study",
        "set_name": "Jumpstart 2022",
        "set": "j22",
        "collector_number": "114",
        "rarity": "rare",
        "price_usd": "75.00",
        "legality_commander": "legal"
    }


# ==============================
# RETRIEVAL AND STORAGE TESTS
# ==============================

def test_get_empty_wishlist(test_file):

    assert wishlist_service.get_wishlist() == []


def test_save_wishlist(sample_card):

    wishlist_service.save_wishlist([sample_card])

    assert wishlist_service.get_wishlist() == [sample_card]


# ==============================
# ADD CARD TESTS
# ==============================

def test_add_to_wishlist(sample_card):

    result = wishlist_service.add_to_wishlist(
        sample_card, "nonfoil", 2
    )

    assert result["quantity"] == 2
    assert result["finish"] == "nonfoil"
    assert wishlist_service.get_wishlist() == [result]


def test_add_duplicate_card(sample_card):

    wishlist_service.add_to_wishlist(
        sample_card, "nonfoil", 2
    )

    wishlist_service.add_to_wishlist(
        sample_card, "nonfoil", 3
    )

    wishlist = wishlist_service.get_wishlist()

    assert len(wishlist) == 1
    assert wishlist[0]["quantity"] == 5


def test_add_different_finishes(sample_card):

    wishlist_service.add_to_wishlist(
        sample_card, "nonfoil", 2
    )

    foil_card = sample_card.copy()
    foil_card["price_usd"] = "100.00"

    wishlist_service.add_to_wishlist(
        foil_card, "foil", 1
    )

    wishlist = wishlist_service.get_wishlist()

    assert len(wishlist) == 2
    assert wishlist[0]["finish"] == "nonfoil"
    assert wishlist[0]["quantity"] == 2
    assert wishlist[1]["finish"] == "foil"
    assert wishlist[1]["quantity"] == 1
    assert wishlist[1]["price_usd"] == "100.00"


def test_add_different_cards(sample_card):

    second_card = sample_card.copy()
    second_card["id"] = "test-card-002"
    second_card["name"] = "Mana Drain"

    wishlist_service.add_to_wishlist(
        sample_card, "nonfoil", 1
    )

    wishlist_service.add_to_wishlist(
        second_card, "nonfoil", 1
    )

    assert len(wishlist_service.get_wishlist()) == 2


# ==============================
# UPDATE TESTS
# ==============================

def test_update_wishlist_entry(sample_card):

    wishlist_service.add_to_wishlist(
        sample_card, "nonfoil", 2
    )

    result = wishlist_service.update_wishlist_entry(
        sample_card["id"], "nonfoil", 5
    )

    assert result is True
    assert wishlist_service.get_wishlist()[0]["quantity"] == 5


def test_update_nonexistent_card(test_file):

    assert wishlist_service.update_wishlist_entry(
        "invalid-id", "nonfoil", 5
    ) is False


def test_update_correct_finish(sample_card):

    wishlist_service.add_to_wishlist(
        sample_card, "nonfoil", 2
    )

    wishlist_service.add_to_wishlist(
        sample_card, "foil", 1
    )

    wishlist_service.update_wishlist_entry(
        sample_card["id"], "foil", 5
    )

    wishlist = wishlist_service.get_wishlist()

    assert wishlist[0]["quantity"] == 2
    assert wishlist[1]["quantity"] == 5


# ==============================
# REMOVAL TESTS
# ==============================

def test_remove_from_wishlist(sample_card):

    wishlist_service.add_to_wishlist(
        sample_card, "nonfoil", 3
    )

    result = wishlist_service.remove_from_wishlist(
        sample_card["id"], "nonfoil"
    )

    assert result is True
    assert wishlist_service.get_wishlist() == []


def test_remove_nonexistent_card(test_file):

    assert wishlist_service.remove_from_wishlist(
        "invalid-id", "nonfoil"
    ) is False


def test_remove_correct_finish(sample_card):

    wishlist_service.add_to_wishlist(
        sample_card, "nonfoil", 2
    )

    wishlist_service.add_to_wishlist(
        sample_card, "foil", 1
    )

    wishlist_service.remove_from_wishlist(
        sample_card["id"], "nonfoil"
    )

    wishlist = wishlist_service.get_wishlist()

    assert len(wishlist) == 1
    assert wishlist[0]["finish"] == "foil"
    assert wishlist[0]["quantity"] == 1


# ==============================
# VALIDATION TESTS
# ==============================

@pytest.mark.parametrize(
    "quantity", [0, -1, 1.5, True, "3"]
)
def test_invalid_add_quantity(sample_card, quantity):

    with pytest.raises(ValueError):

        wishlist_service.add_to_wishlist(
            sample_card, "nonfoil", quantity
        )

    assert wishlist_service.get_wishlist() == []


@pytest.mark.parametrize(
    "quantity", [0, -1, 1.5, True, "3"]
)
def test_invalid_update_quantity(sample_card, quantity):

    wishlist_service.add_to_wishlist(
        sample_card, "nonfoil", 2
    )

    with pytest.raises(ValueError):

        wishlist_service.update_wishlist_entry(
            sample_card["id"], "nonfoil", quantity
        )

    assert wishlist_service.get_wishlist()[0]["quantity"] == 2