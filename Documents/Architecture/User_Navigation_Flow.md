# Project Grimoire — User Navigation Flow

**Date:** December 10, 2026  
**Status:** Intended navigation based on the current prototype

## 1. Main navigation

```mermaid
flowchart TD
    Start([Launch application]) --> Home[Home Dashboard]
    Home <--> G[Grimoires]
    Home <--> S[Card Scanner]
    Home <--> D[Decks]
    Home <--> P[Profile]
    G --> GC[Collection / Wishlist / Favorites]
    S --> SQ[Scan Queue]
    D --> DB[Deck Builder]
    P --> PS[Social and account features]
```

The five bottom navigation tabs provide direct access to their respective main screens wherever the navigation bar is visible. Returning to Home is not required to switch tabs.

## 2. Grimoires and trading

```mermaid
flowchart TD
    G[Grimoires] <--> F[Favorites]
    G <--> C[Collection]
    G <--> W[Wishlist]
    G <--> M[Grimoires actions menu]
    M --> N[New Binder - planned]
    N --> G
    M --> B[Build Trade]
    C -->|Trade Selected| B
    B <--> R[Review Trade]
    R -->|Send Offer| T[Trade History - intended]
```

## 3. Card scanning

```mermaid
flowchart TD
    S[Single Scan] <--> Q[Batch Scan and Queue]
    S <--> E[Edit Card - planned]
    Q <--> E
    Q -->|Scan Another| S
    S --> A[Choose destination binder]
    Q --> A
    A -->|Add cards| C[Collection]
```

## 4. Deck management

```mermaid
flowchart TD
    D[Decks] <--> B[Deck Builder]
    D --> N[New Deck - planned]
    D --> I[Import Deck - planned]
    N --> B
    I --> B
    B <--> A[Add Cards - planned]
    B <--> ST[Deck Stats - planned]
    B <--> CV[Mana Curve - planned]
```

## 5. Profile and social navigation

```mermaid
flowchart TD
    P[My Profile] <--> F[Friends List]
    P <--> A[Add Friends]
    F <--> O[Other Player Profile]
    A -->|Find player| O
    O <--> G[Shared Grimoires]
    O <--> TB[Trade Binder]
    O -->|Request Trade| B[Build Trade]
    TB --> B
    P <--> MG[My Public Grimoires]
    P <--> H[Trade History]
    H <--> TD[Trade Details]
    P <--> PR[Privacy Settings]
    P <--> AC[Account Settings]
    P <--> EP[Edit Profile Picture Overlay]
    F <--> U[Unfriend Confirmation Overlay]
```

## 6. Notifications and shortcuts

```mermaid
flowchart TD
    H[Home Dashboard] <--> N[Notifications Overlay]
    P[Profile] <--> N
    N -->|Friend update| F[Friends / Add Friends]
    N -->|Trade update| T[Trade History / Details]
    H -->|Cards owned| C[Collection]
    H -->|Quick Scan| S[Card Scanner]
    H -->|Quick Trade| B[Build Trade]
    H -->|Grimoires shortcut| G[Grimoires]
    H -->|Deck count| D[Decks]
    P -->|Cards count| C
    P -->|Deck count| D
```

## 7. Navigation rules

- A double-headed arrow indicates intended navigation in both directions, normally through a back button, tab or overlay dismissal.
- A single-headed arrow indicates a forward action or shortcut.
- Bottom tabs allow direct switching between main sections; individual diagrams omit repeated tab links for readability.
- Back returns to the relevant previous screen. Closing an overlay returns to its underlying screen.
- Scrollable lists should retain stationary bottom navigation.
- Actions such as adding cards, sending trade offers and importing decks describe intended application behavior, not implemented functionality.
- This document is a design specification, not an exhaustive verification of every current Figma interaction. Planned destinations and return paths should be checked during implementation.

