
# Database

## Overview

**Module:** `database.py`

**Database:** `IkoNet.db`

Responsible for creating, populating and managing IkoNet's relational database.

The database integrates heterogeneous external datasets into a canonical relational schema centred on biblical events.

## Dependencies

| Library | Responsibility |
|---|---|
| sqlite3 | Database connections and SQL execution |
| Pandas | DataFrame-to-database conversion |

## Database Architecture

The database consists of two logical layers.

| Layer | Responsibility |
|---|---|
| Staging | Retains imported datasets in their source-specific structures |
| Canonical | Stores standardised records and their relationships |

The first imported dataset is stored in the staging table `artworks_dataset`.

## Implemented Entity-Relationship Diagram

```mermaid
erDiagram
    artwork ||--o{ artwork_events : depicts
    events ||--o{ artwork_events : identifies

    artwork {
        INTEGER artworkID PK
        TEXT title
        TEXT artist
        TEXT date
        TEXT image_path
        TEXT rights
    }

    events {
        INTEGER eventID PK
        TEXT event
    }

    artwork_events {
        INTEGER artworkID PK, FK
        INTEGER eventID PK, FK
        FLOAT confidence
    }
```

The `artwork_events` junction table resolves the many-to-many relationship between artworks and biblical events.

## Table Responsibilities

| Table | Type | Responsibility |
|---|---|---|
| `artworks_dataset` | Staging | Imported artwork metadata |
| `artwork` | Entity | Standardised artwork records |
| `events` | Entity | Biblical event catalogue |
| `artwork_events` | Junction | Artwork-to-event associations |

## Class: Dataframe_to_Database

### Attributes

| Attribute | Description |
|---|---|
| `conn` | SQLite database connection |
| `cursor` | Executes SQL statements |

### Methods

| Method | Responsibility |
|---|---|
| `__init__()` | Opens the database connection |
| `check_columns(properties, n)` | Validates the number of columns |
| `choose_properties(name)` | Returns canonical column names |
| `create_artwork(dataframe)` | Creates and populates the artwork table |
| `create_events(dataframe)` | Creates and populates the event catalogue |
| `create_artwork_events()` | Creates artwork-to-event associations |
| `rename_table(dataframe, name, rename_columns=None)` | Renames columns to the canonical schema |
| `drop_table(name)` | Removes a database table |
| `check_open()` | Checks the database connection |
| `close_connection()` | Closes the connection |

## Standalone Functions

### `createStagingTable(df, csv, option='replace')`

Imports a DataFrame into a staging table.

| Parameter | Description |
|---|---|
| `df` | Source DataFrame |
| `csv` | Destination table name |
| `option` | Behaviour when the table already exists |

The default behaviour replaces the existing table.

## Database Population

```mermaid
flowchart TD
    A[Source DataFrame] --> B[Staging Table]
    A --> C[Data Cleaning]
    C --> D[Artworks]
    C --> E[Events]
    B --> F[SQL Joins]
    D --> F
    E --> F
    F --> G[Artwork-Event Junction Table]
```

The current implementation:

1. Imports the source dataset into a staging table.
2. Extracts artwork and event metadata.
3. Standardises database column names.
4. Removes duplicate and null event records.
5. Generates primary keys.
6. Establishes artwork-to-event associations using SQL joins.

## Database Concepts

| Concept | Application |
|---|---|
| Primary key | Uniquely identifies an entity |
| Composite primary key | Uniquely identifies an artwork-event pair |
| Foreign key | References an entity in another table |
| SQL JOIN | Establishes relationships between records |
| Normalisation | Reduces redundant artwork and event information |
| Referential integrity | Maintains valid relationships between entities |

## Proposed Canonical Schema

```mermaid
erDiagram
    artwork ||--o{ artwork_events : depicts
    events ||--o{ artwork_events : identifies
    events ||--o{ event_passage : associates
    passages ||--o{ event_passage : describes
```

The complete schema will connect artwork metadata and biblical passages through a shared event catalogue.

The proposed additions are:

| Table | Responsibility |
|---|---|
| `passages` | Biblical references, scripture text and translations |
| `event_passage` | Many-to-many event-to-scripture associations |

These tables have not yet been implemented.

## Role in Machine Learning

The biblical event identifier acts as a common interface between the database, computer vision and NLP components.

- Computer vision: artwork image to biblical event.
- NLP: textual query to biblical event.
- Database retrieval: biblical event to associated artworks or scripture.

Machine learning predicts relevant events, while the database stores established relationships.

## Current Limitations

- Artwork associations rely on titles rather than unique source identifiers.
- Multiple scene labels are not separated before creating event records.
- Foreign-key enforcement is not explicitly enabled.
- Event IDs are renumbered during event creation.
- The confidence field is not populated.
- Repeated database construction is not idempotent.
- Source-specific ingestion and schema harmonisation remain incomplete.
