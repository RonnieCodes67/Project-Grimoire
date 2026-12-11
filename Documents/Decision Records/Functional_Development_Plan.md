# Project Grimoire — Functional Development Plan

**Version:** 0.1 | **Date:** 2026-12-10

## Purpose

Connect the Figma interface to application logic, one feature at a time. This is a proposed implementation plan, not a finalized API contract. Python is currently used for the prototype; the mobile framework is undecided.

## Development workflow

```mermaid
flowchart TD
 A[Choose a feature] --> B[Review Figma screen]
 B --> C[Define inputs and expected outputs]
 C --> D[Write and test logic]
 D --> E[Connect interface]
 E --> F[Test complete feature]
 F --> G[Document and commit]
 G --> A
```

## Function inventory

| Screen or feature | Proposed function | Input | Output or effect | Status |
|---|---|---|---|---|
| Card lookup | `get_card_data()` | Exact card name | Card name, set, USD price, Commander legality | Prototype written; retest pending |
| Card search | `search_cards()` | Partial name | Matching cards | Planned |
| Card details | `get_card_image()` | Card data | Image URL or unavailable state | Planned |
| Printing selection | `get_card_printings()` | Card identity | Available printings | Planned |
| Price display | `get_card_price()` | Printing ID, finish | Available USD price or unknown | Planned |
| Collection | `add_to_collection()` | Printing ID, quantity, finish, binder ID | Saved collection entry | Planned |
| Grimoires | `calculate_binder_value()` | Binder ID | Total known value and missing-price count | Planned |
| Market changes | `calculate_price_change()` | Previous and current recorded prices | Dollar and percentage change, when calculable | Planned |
| Wishlist | `add_to_wishlist()` | Card or printing ID, binder ID | Saved wishlist entry | Planned |
| Deck Builder | `add_card_to_deck()` | Deck ID, card ID, quantity | Updated deck | Planned |
| Deck Builder | `validate_deck()` | Deck and format | Validation results | Planned |
| Scanner | `scan_card()` | Camera image | Candidate card matches | Planned |
| Scan Queue | `add_to_scan_queue()` | Selected printing, finish, quantity | Updated temporary queue | Planned |
| Scan Queue | `commit_scan_queue()` | Selected queue entries, binder ID | Saved cards | Planned |
| Profile | `get_user_profile()` | User ID | Authorized profile data | Planned |
| Friends | `send_friend_request()` | Recipient ID | Pending request | Planned |
| Trading | `send_trade_request()` | Recipient and offered/requested entries | Pending trade offer | Planned |
| Trading | `confirm_trade_completion()` | Trade ID | Completion confirmation | Planned |
| Privacy | `update_privacy_settings()` | User and visibility preferences | Updated access rules | Planned |

Names are illustrative. Some operations may be combined, split or implemented using framework-specific services.

## First vertical slice: card search

```mermaid
flowchart TD
 A[User enters card name] --> B[Search logic]
 B --> C[Scryfall API]
 C --> D{Result available?}
 D -->|Yes| E[Display matching card data]
 D -->|No or error| F[Show helpful message]
 E --> G[Choose printing and finish]
 G --> H[Choose binder and quantity]
 H --> I[Save to local database]
 I --> J[Refresh collection]
```

### Data responsibilities

- Scryfall: card metadata, printings, image URLs, supported finishes, available price snapshots and format legalities.
- Application logic: search handling, validation, calculations and error handling.
- Local database (planned): owned quantities, selected printings, binders, wishlists, decks and recorded price history.
- Future online backend: accounts, friend requests, privacy enforcement, synchronized collections and trades.
- Interface: user input, loading states, results, errors and navigation.

Daily price changes require historical snapshots or a suitable historical data source; a current Scryfall price alone is insufficient. Missing prices must not be treated as zero-value cards. Exact printing and finish matter for ownership and valuation.

## Suggested implementation order

- [ ] Retest existing exact-name lookup, including missing cards and network failures.
- [ ] Implement partial-name search.
- [ ] Retrieve and display image URLs and printing choices.
- [ ] Decide mobile framework and build a minimal search interface.
- [ ] Design local database and implement saving cards to a binder.
- [ ] Display saved collection and calculate binder value.
- [ ] Implement deck management and validation.
- [ ] Investigate camera recognition and batch scanning.
- [ ] Design authentication, synchronization and social/trading services.

## First feature acceptance criteria

A user can enter a card name, receive matching results, distinguish a missing result from a network error, and view available card details. The later collection slice must let the user choose a printing and supported finish, save quantity to a binder and retrieve it after restarting the application.

## Open decisions

Mobile framework, database technology, cloud provider, authentication design, scanner recognition method and price-history strategy are not finalized. This plan should be updated as implementation progresses.
