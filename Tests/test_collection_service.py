import pytest
from lib.Services import collection_service as cs


@pytest.fixture
def test_collection(tmp_path, monkeypatch):

    test_file = tmp_path / "collection.json"

    monkeypatch.setattr(cs, "COLLECTION_FILE", test_file)

    return test_file


@pytest.fixture
def sample_card():

    return {
        "id": "test-card-001",
        "name": "Sol Ring",
        "set_name": "Commander Masters",
        "set": "cmm",
        "collector_number": "396",
        "rarity": "uncommon",
        "price_usd": "2.50"
    }


def test_get_collection(test_collection):

    collection = cs.get_collection()

    assert isinstance(collection, list)
    assert collection == []


def test_save_collection(test_collection, sample_card):

    cs.save_collection([sample_card])

    assert test_collection.exists()
    assert cs.get_collection() == [sample_card]


def test_add_to_collection(test_collection, sample_card):

    cs.add_to_collection(sample_card, "nonfoil", 3)

    collection = cs.get_collection()

    assert len(collection) == 1
    assert collection[0]["name"] == "Sol Ring"
    assert collection[0]["quantity"] == 3
    assert collection[0]["finish"] == "nonfoil"


def test_duplicate_card(test_collection, sample_card):

    cs.add_to_collection(sample_card, "nonfoil", 3)
    cs.add_to_collection(sample_card, "nonfoil", 2)

    collection = cs.get_collection()

    assert len(collection) == 1
    assert collection[0]["quantity"] == 5


def test_different_finishes(test_collection, sample_card):

    cs.add_to_collection(sample_card, "nonfoil", 3)
    cs.add_to_collection(sample_card, "foil", 2)

    collection = cs.get_collection()

    assert len(collection) == 2
    assert collection[0]["finish"] == "nonfoil"
    assert collection[1]["finish"] == "foil"


def test_update_card_quantity(test_collection, sample_card):

    cs.add_to_collection(sample_card, "nonfoil", 3)

    result = cs.update_card_quantity(
        sample_card["id"], "nonfoil", 10
    )

    collection = cs.get_collection()

    assert result is True
    assert collection[0]["quantity"] == 10


def test_remove_from_collection(test_collection, sample_card):

    cs.add_to_collection(sample_card, "nonfoil", 3)

    result = cs.remove_from_collection(
        sample_card["id"], "nonfoil"
    )

    assert result is True
    assert cs.get_collection() == []


def test_invalid_quantity(test_collection, sample_card):

    with pytest.raises(ValueError):
        cs.add_to_collection(sample_card, "nonfoil", -1)

    assert cs.get_collection() == []