
# System Architecture

## Overview

IkoNet is a machine learning project exploring semantic retrieval between Christian artwork and biblical scripture.

The current implementation focuses on data acquisition, organisation, relational storage and image inspection.

## Module Responsibilities

| Module | Responsibility |
|---|---|
| `data_cleaner.py` | CSV ingestion and column selection |
| `database.py` | Relational database creation and management |
| `image_viewer.py` | Image retrieval, display and export |
| `main.py` | Manual integration and execution |

## Data Processing Pipeline

```mermaid
flowchart TD
    A[artworks.csv] --> B[data_cleaner.py]
    B --> C[Raw DataFrame]
    C --> D[Staging Table]
    C --> E[Column Selection]
    E --> F[Cleaned DataFrames]
    F --> G[database.py]
    G --> H[Relational Tables]
    D --> I[IkoNet.db]
    H --> I
```

The pipeline follows the ETL architecture:

- **Extract:** Load source artwork metadata.
- **Transform:** Select and standardise relevant columns.
- **Load:** Store the data in an SQLite database.

## Image Inspection Pipeline

```mermaid
flowchart TD
    A[IkoNet.db] --> B[main.py]
    B --> C[DataFrame]
    C --> D[image_viewer.py]
    D --> E[Remote Image URL]
    E --> F[Pillow Image Object]
    F --> G[Display Image]
    F --> H[Save JPEG]
```

The image inspection module retrieves artwork images using URLs stored in the dataset.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Dataset manipulation |
| SQLite | Relational data storage |
| SQLAlchemy | Database access |
| Pillow | Image processing |
| urllib | HTTP image retrieval |

## Current Implementation Scope

- CSV ingestion and column selection.
- Relational database creation.
- Artwork and event associations.
- Individual image inspection.
- Event-based image export.

Database initialisation currently requires manual execution. Model training, inference and automated dataset ingestion are not yet implemented in the documented modules.
