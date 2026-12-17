import pytest
from lib.Services import grimoire_service as gs
from lib.Services import collection_service as cs


# ==========================
# Test Fixtures
# ==========================

@pytest.fixture
def test_files(tmp_path, monkeypatch):
    grimoire_file = tmp_path / "grimoires.json"
    collection_file = tmp_path / "collection.json"

    monkeypatch.setattr(gs, "GRIMOIRE_FILE", grimoire_file)
    monkeypatch.setattr(cs, "COLLECTION_FILE", collection_file)

    return grimoire_file, collection_file


@pytest.fixture
def sample_grimoire(test_files):
    return gs.create_grimoire(
        "Commander Grimoire",
        "My favorite Commander cards",
        "Design/Assets/Black Grimoire.png"
    )


@pytest.fixture
def sample_card(test_files):
    card = {
        "id": "test-card-001",
        "name": "Sol Ring",
        "set_name": "Commander Masters",
        "rarity": "uncommon",
        "price_usd": "2.50"
    }

    return cs.add_to_collection(card, "nonfoil", 5)


# ==========================
# Grimoire CRUD Tests
# ==========================

def test_get_grimoire(test_files):
    assert gs.get_grimoire() == []


def test_save_grimoires(test_files):
    data = [{"id": "test-grimoire", "name": "Test Grimoire"}]

    gs.save_grimoires(data)

    assert test_files[0].exists()
    assert gs.get_grimoire() == data


def test_create_grimoire(sample_grimoire):
    assert sample_grimoire["name"] == "Commander Grimoire"
    assert sample_grimoire["id"]
    assert sample_grimoire["is_favorite"] is False
    assert sample_grimoire["cards"] == []
    assert gs.get_grimoire() == [sample_grimoire]


def test_unique_grimoire_ids(test_files):
    first = gs.create_grimoire("First Grimoire")
    second = gs.create_grimoire("Second Grimoire")

    assert first["id"] != second["id"]


def test_rename_grimoire(sample_grimoire):
    updated = gs.rename_grimoire(
        sample_grimoire["id"],
        "  Updated Grimoire  "
    )

    assert updated["name"] == "Updated Grimoire"
    assert updated["id"] == sample_grimoire["id"]
    assert gs.get_grimoire()[0] == updated


def test_rename_empty_name(sample_grimoire):
    with pytest.raises(ValueError):
        gs.rename_grimoire(sample_grimoire["id"], "   ")

    assert gs.get_grimoire()[0] == sample_grimoire


def test_delete_grimoire(sample_grimoire):
    deleted = gs.delete_grimoire(sample_grimoire["id"])

    assert deleted == sample_grimoire
    assert gs.get_grimoire() == []


def test_invalid_grimoire_id(test_files):
    with pytest.raises(ValueError):
        gs.rename_grimoire("invalid-id", "New Name")

    with pytest.raises(ValueError):
        gs.delete_grimoire("invalid-id")

    with pytest.raises(ValueError):
        gs.update_grimoire("invalid-id", {"name": "New Name"})


# ==========================
# Grimoire Update Tests
# ==========================

def test_update_grimoire(sample_grimoire):
    updated = gs.update_grimoire(
        sample_grimoire["id"],
        {
            "name": "  New Grimoire  ",
            "description": "Updated description",
            "cover_image": "new_cover.png",
            "is_favorite": True
        }
    )

    assert updated["name"] == "New Grimoire"
    assert updated["description"] == "Updated description"
    assert updated["cover_image"] == "new_cover.png"
    assert updated["is_favorite"] is True

    assert updated["id"] == sample_grimoire["id"]
    assert updated["cards"] == sample_grimoire["cards"]
    assert gs.get_grimoire()[0] == updated


def test_partial_update(sample_grimoire):
    updated = gs.update_grimoire(
        sample_grimoire["id"],
        {"description": "New description"}
    )

    assert updated["description"] == "New description"
    assert updated["name"] == sample_grimoire["name"]
    assert updated["cover_image"] == sample_grimoire["cover_image"]


@pytest.mark.parametrize("new_data", [
    {"id": "different-id"},
    {"cards": []},
    {"invalid_key": "invalid_value"},
    {"name": ""},
    {"name": "   "},
    {"name": 123},
    {"is_favorite": "true"},
    {"is_favorite": 1}
])
def test_invalid_update(sample_grimoire, new_data):
    with pytest.raises(ValueError):
        gs.update_grimoire(sample_grimoire["id"], new_data)

    assert gs.get_grimoire()[0] == sample_grimoire


# ==========================
# Favorites Tests
# ==========================

def test_add_to_favorites(sample_grimoire):
    updated = gs.add_to_favorites(sample_grimoire["id"])

    assert updated["is_favorite"] is True
    assert gs.get_grimoire()[0]["is_favorite"] is True


def test_remove_from_favorites(sample_grimoire):
    gs.add_to_favorites(sample_grimoire["id"])

    updated = gs.remove_from_favorites(sample_grimoire["id"])

    assert updated["is_favorite"] is False
    assert gs.get_grimoire()[0]["is_favorite"] is False


# ==========================
# Card Assignment Tests
# ==========================

def test_add_card_to_grimoire(sample_grimoire, sample_card):
    updated = gs.add_card_to_grimoire(
        sample_grimoire["id"],
        sample_card["id"],
        "nonfoil",
        3
    )

    assert len(updated["cards"]) == 1
    assert updated["cards"][0]["card_id"] == sample_card["id"]
    assert updated["cards"][0]["finish"] == "nonfoil"
    assert updated["cards"][0]["quantity"] == 3

    assert gs.get_grimoire()[0] == updated
    assert cs.get_collection()[0]["quantity"] == 5


def test_duplicate_card_assignment(sample_grimoire, sample_card):
    gs.add_card_to_grimoire(
        sample_grimoire["id"], sample_card["id"], "nonfoil", 2
    )

    updated = gs.add_card_to_grimoire(
        sample_grimoire["id"], sample_card["id"], "nonfoil", 3
    )

    assert len(updated["cards"]) == 1
    assert updated["cards"][0]["quantity"] == 5
    assert gs.get_grimoire()[0] == updated


def test_insufficient_quantity(sample_grimoire, sample_card):
    with pytest.raises(ValueError, match="Not enough"):
        gs.add_card_to_grimoire(
            sample_grimoire["id"],
            sample_card["id"],
            "nonfoil",
            6
        )

    assert gs.get_grimoire()[0]["cards"] == []


def test_card_not_owned(sample_grimoire):
    with pytest.raises(ValueError, match="Card not found"):
        gs.add_card_to_grimoire(
            sample_grimoire["id"],
            "invalid-card-id",
            "nonfoil",
            1
        )


def test_invalid_card_finish(sample_grimoire, sample_card):
    with pytest.raises(ValueError, match="Card not found"):
        gs.add_card_to_grimoire(
            sample_grimoire["id"],
            sample_card["id"],
            "foil",
            1
        )


@pytest.mark.parametrize("quantity", [0, -1, 1.5, True, "3"])
def test_invalid_assignment_quantity(
    sample_grimoire, sample_card, quantity
):
    with pytest.raises(ValueError, match="positive integer"):
        gs.add_card_to_grimoire(
            sample_grimoire["id"],
            sample_card["id"],
            "nonfoil",
            quantity
        )

    assert gs.get_grimoire()[0]["cards"] == []


def test_assignment_invalid_grimoire(sample_card):
    with pytest.raises(ValueError, match="not found"):
        gs.add_card_to_grimoire(
            "invalid-grimoire-id",
            sample_card["id"],
            "nonfoil",
            1
        )


def test_assign_cards_across_grimoires(sample_grimoire, sample_card):
    second = gs.create_grimoire("Second Grimoire")

    gs.add_card_to_grimoire(
        sample_grimoire["id"], sample_card["id"], "nonfoil", 3
    )

    gs.add_card_to_grimoire(
        second["id"], sample_card["id"], "nonfoil", 2
    )

    grimoires = gs.get_grimoire()

    assert grimoires[0]["cards"][0]["quantity"] == 3
    assert grimoires[1]["cards"][0]["quantity"] == 2

    with pytest.raises(ValueError, match="Not enough"):
        gs.add_card_to_grimoire(
            second["id"], sample_card["id"], "nonfoil", 1
        )

    assert gs.get_grimoire() == grimoires
    assert cs.get_collection()[0]["quantity"] == 5


def test_delete_grimoire_preserves_collection(
    sample_grimoire, sample_card
):
    gs.add_card_to_grimoire(
        sample_grimoire["id"], sample_card["id"], "nonfoil", 5
    )

    gs.delete_grimoire(sample_grimoire["id"])

    assert gs.get_grimoire() == []
    assert cs.get_collection()[0]["quantity"] == 5

    new_grimoire = gs.create_grimoire("New Grimoire")

    updated = gs.add_card_to_grimoire(
        new_grimoire["id"], sample_card["id"], "nonfoil", 5
    )

    assert updated["cards"][0]["quantity"] == 5