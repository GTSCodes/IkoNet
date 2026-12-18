
# Project Setup

## Prerequisites

- Python
- Git
- Internet connection for image retrieval
- Source dataset files

## Environment Setup

Navigate to the IkoNet repository root and create a virtual environment:

```bash
python -m venv IkoNenv
```

Activate the environment.

### Windows PowerShell

```powershell
.\IkoNenv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
source IkoNenv/bin/activate
```

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

## Initial Dataset

The first artwork dataset should be located at:

```text
data/artworks.csv
```

Additional datasets may be introduced as source-specific transformation rules are developed.

## Database Initialisation

The database is generated locally as `IkoNet.db`.

```mermaid
flowchart TD
    A[Source Dataset] --> B[Load DataFrame]
    B --> C[Create Staging Table]
    B --> D[Extract Artwork Metadata]
    B --> E[Extract Event Metadata]
    D --> F[Create Artwork Table]
    E --> G[Create Events Table]
    C --> H[Create Artwork-Event Table]
    F --> H
    G --> H
```

### Initial Database Construction

The following example demonstrates how to initialise a fresh database using the existing modules.

Do not execute it against an existing database. Back up any existing data before rebuilding.

```python
from pathlib import Path
from data_cleaner import CleanDataset
from database import Dataframe_to_Database, createStagingTable

if Path("IkoNet.db").exists():
    raise FileExistsError("Database already exists.")

artwork_data = CleanDataset([
    "title",
    "artist_slug",
    "year",
    "image_url",
    "rights_uri"
])

event_data = CleanDataset(["scene_slugs"])

df = artwork_data.load_dataset("data/artworks.csv")

createStagingTable(df, "artworks_dataset")

db = Dataframe_to_Database()

try:
    db.create_artwork(artwork_data.clean_dataframe(df))
    db.create_events(event_data.clean_dataframe(df))
    db.create_artwork_events()
finally:
    db.close_connection()
```

The example reproduces the current database construction logic, including its existing limitations. It is not an automated ingestion system.

## Expected Database Tables

| Table | Responsibility |
|---|---|
| `artworks_dataset` | Source dataset staging table |
| `artwork` | Canonical artwork records |
| `events` | Biblical event records |
| `artwork_events` | Artwork-to-event associations |

## Running IkoNet

Once the database and staging table exist, execute:

```bash
python main.py
```

The current implementation attempts to display the fifteenth artwork, print its scene label and save the image locally.

## Local Files

Large datasets, downloaded images, virtual environments and generated databases should be excluded from Git where appropriate, using `.gitignore`.

Ensure that source information and dataset construction instructions remain available for reproducibility.

## Current Setup Limitations

- Database initialisation is performed manually.
- No dedicated setup script or CLI is currently implemented.
- Rebuilding existing tables is not yet idempotent.
- Additional source datasets require individual preprocessing.
