
# Data Cleaner

## Overview

**Module:** `data_cleaner.py`

Responsible for loading CSV datasets and extracting the columns required for database construction.

This module implements the Extract and Transform stages of the ETL pipeline.

## Dependencies

| Library | Functionality |
|---|---|
| Pandas | CSV ingestion and DataFrame manipulation |

## Class Diagram

```mermaid
classDiagram
    class CleanDataset {
        +column_names
        +__init__(column_names=None)
        +load_dataset(dataset_path) DataFrame
        +clean_dataframe(df) DataFrame
    }
```

## Attributes

| Attribute | Description |
|---|---|
| `column_names` | List of columns to extract from the source dataset |

## Methods

### `__init__(column_names=None)`

Initialises the class with the desired column names.

### `load_dataset(dataset_path)`

Loads a CSV file using `pandas.read_csv()`.

| Parameter | Description |
|---|---|
| `dataset_path` | Path to the source CSV file |

**Returns:** Pandas DataFrame.

### `clean_dataframe(df)`

Selects the columns specified during initialisation.

| Parameter | Description |
|---|---|
| `df` | Source DataFrame |

**Returns:** Filtered DataFrame, or an instructional string if no column names were supplied.

## Data Flow

```mermaid
flowchart TD
    A[Source CSV] --> B[load_dataset]
    B --> C[Raw DataFrame]
    C --> D[clean_dataframe]
    E[Selected Column Names] --> D
    D --> F[Filtered DataFrame]
```

## Usage

```python
from data_cleaner import CleanDataset

cleaner = CleanDataset([
    "title",
    "artist_slug",
    "year",
    "image_url",
    "rights_uri"
])

df = cleaner.load_dataset("data/artworks.csv")
cleaned_df = cleaner.clean_dataframe(df)
```

## Module Relationships

The resulting DataFrame can be passed to `database.py` for storage in SQLite.

## Current Limitations

- Cleaning consists only of column selection.
- Missing values and duplicate records are not handled.
- Column existence and data types are not explicitly validated.
- Return types are inconsistent when no column names are supplied.
- Pillow and BytesIO are imported but currently unused.
```
