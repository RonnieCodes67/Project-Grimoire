# Project Grimoire

*Your collection. Your decks. Your Grimoire.*

**Status:** Early development — Python proof of concept

## Overview

Project Grimoire is a personal software engineering project aimed at building a mobile application for managing physical Magic: The Gathering (MTG) card collections, constructing decks, and tracking card values.

The goal is to create a centralized, intuitive experience that bridges physical card collecting and digital collection management.

## UI/UX Design

Project Grimoire's interface is designed and prototyped in Figma.

[View Interactive Figma Prototype](https://www.figma.com/proto/hgRUrWLSTEfzUXnUDrOGjZ/Project-Grimoire?node-id=0-1&t=A0fVlTLunt9Gt3rL-1)

The prototype demonstrates the planned application interface,
navigation, collection management, deck building, card scanning,
social features, and trading workflows.

## Features

### Initial prototype

- [x] Scryfall API integration
- [x] Exact card name lookup
- [x] Card information, USD pricing, and Commander legality retrieval
- [x] Dedicated Scryfall service module (refactored implementation pending testing)
- [x] Initial UI/UX designs in Figma

### Planned features

- [ ] Partial card name searching and printing selection
- [ ] Local collection storage
- [ ] Camera-based card scanning
- [ ] Custom digital binders (Grimoires)
- [ ] Wishlists and favorites
- [ ] Collection valuation and market price tracking
- [ ] Deck construction using owned and unowned cards
- [ ] Deck import from supported external platforms
- [ ] Mobile interface and navigation

## Technology Stack

| Technology | Purpose | Status |
| --- | --- | --- |
| Python | Functional prototype | In use |
| Requests | HTTP requests | In use |
| Scryfall API | MTG card data | In use |
| Figma | UI/UX design and prototyping | In use |
| SQLite | Local data storage | Proposed |
| Flutter / Dart | Mobile application development | Under consideration |
| Git / GitHub | Version control and collaboration | Planned |

## Getting Started

The current implementation is a command-line Python prototype, not a finished mobile application.

### Prerequisites

- Python 3.11 or a compatible Python 3 version
- Requests library
- Internet connection

From the project root, using your configured Python environment:

```bash
python -m pip install requests
python lib/main.py
```

Enter an exact card name, such as `Sol Ring`, when prompted. The prototype retrieves card information from Scryfall. The returned printing may not match a specific physical card, and pricing may be unavailable.

## Project Structure

```text
Project Grimoire/
├── Design/
│   ├── Assets/
│   ├── Mockups/
│   └── References/
├── Documents/
│   ├── API/
│   ├── Architecture/
│   ├── Database/
│   ├── Decision Records/
│   ├── Development Logs/
│   ├── Requirements/
│   └── Testing/
├── lib/
│   ├── Services/
│   │   └── scryfall_service.py
│   └── main.py
├── .gitignore
└── README.md
```

## Development Roadmap

1. Establish the card data integration and validate the prototype.
2. Implement card searching and local collection storage.
3. Select the mobile architecture and implement the core interface.
4. Develop collection management and deck-building features.
5. Integrate card scanning and market price tracking.
6. Test, refine, and prepare the application for release.

## Documentation

The `Documents/` directory is intended to contain requirements, architecture, API documentation, database designs, decision records, development logs, and testing documentation as the project evolves.

## Learning Objectives

- API integration and error handling
- Modular software architecture
- Database design and data persistence
- Mobile application development
- UI/UX design
- Version control, testing, and technical documentation

This project uses AI-assisted learning, debugging, and documentation alongside hands-on development.

## Acknowledgments

- [Scryfall](https://scryfall.com/) — Magic: The Gathering card data.
- Wizards of the Coast — Magic: The Gathering.

Project Grimoire is an unofficial personal project and is not affiliated with or endorsed by Wizards of the Coast or Scryfall.
