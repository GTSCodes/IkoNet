
# Main

## Overview

**Module:** `main.py`

Acts as the current execution point for IkoNet, coordinating functionality from the individual project modules.

The script is currently used for manual database construction, module integration and artwork inspection.

## Module Dependencies

| Module | Responsibility |
|---|---|
| `data_cleaner.py` | Dataset extraction and transformation |
| `database.py` | Database construction and management |
| `image_viewer.py` | Artwork image inspection and export |

## Library Dependencies

| Library | Responsibility |
|---|---|
| Pandas | Reading SQL tables and manipulating DataFrames |
| SQLAlchemy | Connecting to the SQLite database |
| sqlite3 | Direct database operations |

## Current Execution Flow

```mermaid
flowchart TD
    A[main.py] --> B[Connect to IkoNet.db]
    B --> C[Read artworks_dataset]
    C --> D[Create DataFrame]
    D --> E[Assign Sequential Artwork IDs]
    E --> F[Select Artwork Row]
    F --> G[image_viewer.view_image]
    G --> H[Display Image]
    G --> I[Print Scene Label]
    G --> J[Save JPEG]
```

The active implementation retrieves the fifteenth artwork record, displays its image, prints its scene label and saves it as `15.jpg`.

Database construction operations are currently commented out and executed manually when required.

## Execution

```bash
python main.py
```

The database and the `artworks_dataset` staging table must already exist.

## Intended Architecture

The main module will eventually provide a structured interface for executing established IkoNet workflows.

```mermaid
flowchart TD
    A[User Command] --> B[main.py]
    B --> C[Dataset Ingestion]
    B --> D[Dataset Inspection]
    B --> E[Model Training]
    B --> F[Model Evaluation]
    B --> G[Inference]
```

The underlying functionality should remain within independent, reusable modules.

A command-line interface may be introduced for repeatable operations, while interactive notebooks may be used for dataset exploration and model evaluation.

These interfaces are not yet implemented.

## Current Limitations

- Operations are selected by manually modifying the script.
- The inspected artwork row is hardcoded.
- Sequential artwork identifiers are generated from DataFrame row order rather than retrieved from the canonical artwork table.
- No command-line argument parsing is implemented.
- Dataset ingestion is not yet automated.
