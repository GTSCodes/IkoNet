
# Project Dependencies

## External Libraries

| Library | Version | Responsibility |
|---|---|---|
| Pandas | 3.1.2 | CSV ingestion, DataFrame manipulation and database operations |
| Pillow | 13.0.0 | Image loading, display and saving |
| SQLAlchemy | 2.1.10 | Database connectivity and SQL table access |

## Python Standard Library

These modules are included with Python and do not require separate installation.

| Module | Responsibility |
|---|---|
| `sqlite3` | SQLite database connections and SQL execution |
| `urllib.request` | Retrieving remote image data |
| `io.BytesIO` | Storing binary image data in memory |
| `pathlib` | File and directory path management |

## Module Dependencies

| Module | Libraries |
|---|---|
| `data_cleaner.py` | Pandas |
| `database.py` | sqlite3, Pandas |
| `image_viewer.py` | Pillow, Pandas, urllib.request, BytesIO, pathlib |
| `main.py` | Pandas, SQLAlchemy |

Only libraries contributing to the implemented functionality are listed above.

## Additional Installed Packages

The project requirements also include:

| Library | Purpose |
|---|---|
| NumPy | Numerical and array operations |
| ImageHash | Image hashing and similarity comparison |
| SciPy | Scientific computation |
| PyWavelets | Wavelet transformations |
| Requests | HTTP communication |

These packages are not directly used by the currently documented functionality but may support other dependencies or ongoing development.

## Installation

Install the project dependencies using:

```bash
python -m pip install -r requirements.txt
```

## Dependency Management

The `requirements.txt` file records the project's external dependencies and package versions.

Standard-library modules should not be included in this file. Dependency versions should be updated when the project environment changes.
