import json
from pathlib import Path

DECKS_FILE = Path(__file__).resolve().parents[2] / "Data" / "decks.json"

# 
def get_decks():

    if not DECKS_FILE.exists():
        return []

    with open(DECKS_FILE, "r", encoding="utf-8") as file:
        decks = json.load(file)

    return decks

def get_deck(deck_id):

    decks = get_deck()

    for deck in decks:

        if deck["id"] == deck_id:

            return deck

    raise ValueError(f"Deck with ID {deck_id} not found.")

def create_deck():
    raise NotImplementedError

def rename_deck():
    raise NotImplementedError

def delete_deck():
    raise NotImplementedError

def add_card_to_deck():
    raise NotImplementedError

def remove_card_from_deck():
    raise NotImplementedError

def update_deck_card_quantity():
    raise NotImplementedError

def validate_deck():
    raise NotImplementedError

def calculate_mana_curve():
    raise NotImplementedError

def import_deck():
    raise NotImplementedError

# ==========================================
# FUTURE DEVELOPMENT: MULTI-FORMAT SUPPORT
# ==========================================
# Initial development will focus on Commander.
#
# Future versions should support additional MTG formats:
# Standard, Modern, Pioneer, Legacy, Pauper, Vintage,
# and Brawl.
#
# Keep general deck operations format-independent.
# Format-specific validation should account for:
# - Minimum and maximum deck sizes
# - Card copy limits and exceptions
# - Card legality and banned/restricted cards
# - Commander and color identity requirements
# - Sideboard requirements and restrictions
#
# Use deck_format to determine which validation rules
# apply to each deck.
#
# Avoid hardcoding Commander-specific rules into
# general deck management functions.
#
# Design principle: Commander-first, not Commander-only.
# ==========================================