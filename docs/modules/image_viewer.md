
# Image Viewer

## Overview

**Module:** `image_viewer.py`

Responsible for retrieving artwork images from remote sources, displaying individual images and exporting groups of images associated with biblical events.

The module supports manual dataset inspection and visual validation.

## Dependencies

| Library | Responsibility |
|---|---|
| Pillow | Opening, displaying and saving images |
| Pandas | Filtering and accessing artwork records |
| urllib.request | HTTP image retrieval |
| io.BytesIO | In-memory binary data storage |
| pathlib | File and directory management |

## Functions

### `convert(img_url)`

Retrieves a remote image and converts its binary data into a Pillow image object.

| Parameter | Description |
|---|---|
| `img_url` | Remote image URL |

**Returns:** Pillow image object.

```mermaid
flowchart TD
    A[Image URL] --> B[HTTP Request]
    B --> C[Binary Response]
    C --> D[BytesIO Buffer]
    D --> E[Pillow Image Object]
```

### `view_image(df, n, name=None, print_column=None)`

Retrieves and displays an individual artwork from a DataFrame.

| Parameter | Description |
|---|---|
| `df` | DataFrame containing artwork metadata |
| `n` | One-based DataFrame row number |
| `name` | Optional output filename |
| `print_column` | Optional metadata column to print |

**Returns:** None.

### `save_event_images(df, event, event_col='event', image_col='image_path', folder=None)`

Retrieves and saves images associated with a specified biblical event.

| Parameter | Description |
|---|---|
| `df` | DataFrame containing events and image URLs |
| `event` | Biblical event to filter by |
| `event_col` | Column containing event labels |
| `image_col` | Column containing image URLs |
| `folder` | Destination directory |

**Returns:** None.

Images are saved using their corresponding `artworkID` as the filename.

## Functional Architecture

```mermaid
flowchart TD
    A[Artwork DataFrame] --> B[view_image]
    A --> C[save_event_images]
    C --> D[Filter by Event]
    B --> E[convert]
    D --> E
    E --> F[Pillow Image]
    F --> G[Display]
    F --> H[Save JPEG]
```

## Usage

### Inspect an individual artwork

```python
view_image(
    df,
    15,
    name="15",
    print_column="scene_slugs"
)
```

### Export artworks associated with an event

```python
save_event_images(
    df,
    event="judgment",
    event_col="scene_slugs",
    image_col="image_url",
    folder="data/judgment_labels"
)
```

## Module Relationships

The module accepts DataFrames obtained from the staging or canonical database tables, provided they contain the required image URLs and metadata columns.

## Current Limitations

- Image retrieval requires an internet connection.
- HTTP retries and rate limiting are not implemented.
- Row selection assumes a consecutive zero-based DataFrame index.
- Event filtering uses exact string matching.
- JPEG conversion may fail for incompatible image modes.
- The output folder must currently be supplied when exporting event images.
- Image filenames depend on the artwork identifiers provided by the DataFrame.
