import json
from lib.Services import deck_service


def test_get_decks(tmp_path, monkeypatch):

    decks_file = tmp_path / "decks.json"

    monkeypatch.setattr(
        deck_service, "DECKS_FILE", decks_file
    )

    decks = [{"id": "deck-001", "name": "Yuriko"}]

    decks_file.write_text(json.dumps(decks), encoding="utf-8")

    assert deck_service.get_decks() == decks


def test_get_deck(tmp_path, monkeypatch):

    decks_file = tmp_path / "decks.json"

    monkeypatch.setattr(
        deck_service, "DECKS_FILE", decks_file
    )

    decks = [
        {"id": "deck-001", "name": "Yuriko"},
        {"id": "deck-002", "name": "Obeka"}
    ]

    decks_file.write_text(json.dumps(decks), encoding="utf-8")

    assert deck_service.get_deck("deck-002") == decks[1]

def test_create_deck():
    raise NotImplementedError

def test_rename_deck():
    raise NotImplementedError

def test_delete_deck():
    raise NotImplementedError

def test_add_card_to_deck():
    raise NotImplementedError

def test_remove_card_from_deck():
    raise NotImplementedError

def test_update_deck_card_quantity():
    raise NotImplementedError

def test_validate_deck():
    raise NotImplementedError

def test_calculate_mana_curve():
    raise NotImplementedError

def test_import_deck():
    raise NotImplementedError

