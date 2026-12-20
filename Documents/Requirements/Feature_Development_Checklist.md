# Project Grimoire — Feature Development Checklist

Functions grouped by service (`lib/Services/`). Checked = implemented and verified; unchecked = still to develop or verify. Function names are provisional.

## `scryfall_service.py`

- [x] `api_request()` — HTTP response (written; retest pending)
- [x] `get_card_data()` — Name, set, USD price, Commander legality (written; retest pending)
- [x] `search_card()` — First page of matching cards (stub)
- [x] `get_card_image()` — Image URL or unavailable state (stub)
- [x] `get_card_printings()` — Available printings (stub)
- [x] `get_card_price()` — USD price or unknown (stub)

## `collection_service.py`

- [x] `add_to_collection()` — Saved entry (stub)
- [x] `remove_from_collection()` — Reduced quantity or removed entry
- [x] `get_collection()` — Owned entries
- [x] `update_card_quantity()` — Updated entry


## `grimoire_service.py`

- [x] `create_grimoire()` — New binder
- [x] `get_grimoires()` — Binders
- [x] `rename_grimoire()` — Updated binder
- [x] `update_grimoire()` — Updated binder
- [x] `delete_grimoire()` — Delete binder without silently losing owned cards
- [x] `add_to_favorites()` — Favorite binder
- [x] `remove_from_favorites()` — Unfavorite binder

## `pricing_service.py`

- [x] `calculate_collection_value()` — Known total and missing-price count (stub)
- [x] `calculate_binder_value()` — Known total and missing-price count
- [x] `get_card_price_change()` — Historical price change (stub)
- [x] `calculate_price_change()` — Dollar and percentage change when calculable

## `wishlist_service.py`

- [x] `add_to_wishlist()` — Saved wishlist entry (stub)
- [x] `remove_from_wishlist()` — Removed entry (stub)
- [x] `get_wishlist()` — Wishlist entries
- [x] `update_wishlist_entry()` — Updated entry

## `deck_service.py`

- [] `add_card_to_deck()` — Updated deck (stub)
- [] `remove_card_from_deck()` — Updated deck (stub)
- [] `validate_deck()` — Validation results (stub)
- [] `create_deck()` — New deck
- [] `get_decks()` — Deck list
- [] `get_deck()` — Deck contents
- [] `rename_deck()` — Updated deck
- [] `delete_deck()` — Removed deck
- [] `update_deck_card_quantity()` — Updated deck
- [] `calculate_mana_curve()` — Mana curve
- [] `import_deck()` — Parsed deck or errors

## `scanner_service.py`

- [] `scan_card()` — Candidate matches (stub)
- [] `add_scanned_card_to_queue()` — Updated queue (stub)
- [] `add_scanned_card_to_collection()` — Saved entry via collection service (stub)
- [] `get_scan_queue()` — Queued entries
- [] `update_scan_queue_entry()` — Updated entry
- [] `remove_from_scan_queue()` — Removed entry
- [] `clear_scan_queue()` — Empty queue
- [] `commit_scan_queue()` — Saved cards; retain failed entries

## `user_service.py`

- [] `get_user_profile()` — Authorized profile data (stub)
- [] `update_user_profile()` — Updated profile
- [] `update_privacy_settings()` — Updated access rules (stub)
- [] `get_public_grimoires()` — Authorized visible binders

## `friend_service.py`

- [] `send_friend_request()` — Pending request (stub)
- [] `accept_friend_request()` — Accepted request (stub)
- [] `decline_friend_request()` — Declined request (stub)
- [] `remove_friend()` — Removed friendship (stub)
- [] `get_friends()` — Authorized friend list
- [] `search_users()` — Matching profiles
- [] `get_friend_requests()` — Pending requests

## `trade_service.py`

- [] `send_trade_request()` — Pending offer
- [] `confirm_trade_completion()` — Completion confirmation (stub)
- [] `get_trade_history()` — Authorized trades
- [] `get_trade_details()` — Authorized details
- [] `accept_trade_request()` — Accepted offer, not physical completion
- [] `decline_trade_request()` — Declined offer
- [] `cancel_trade_request()` — Cancelled eligible offer

## `auth_service.py`

- [] `register_user()` — Account or validation error
- [] `login()` — Authenticated session
- [] `logout()` — Ended session

## `notification_service.py`

- [] `get_notifications()` — Authorized notifications
- [] `mark_notification_as_read()` — Read state
