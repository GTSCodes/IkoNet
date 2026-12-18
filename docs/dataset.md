
# Dataset Organisation


## Overview

**Module:** `data_cleaner.py`

Responsible for extracting and transforming heterogeneous
source datasets into a consistent structure suitable for
IkoNet's canonical relational schema.

Different source datasets may contain different column names,
data types, identifiers and annotation formats.

The module currently implements CSV ingestion and column
selection. Its intended responsibilities include schema
mapping, schema harmonisation and data validation.

## Data Dictionary

### Artwork Metadata

| Column | Description |
|---|---|
| `artwork_slug` | Unique artwork identifier in the source dataset |
| `title` | Artwork title |
| `artist_slug` | Artist identifier |
| `artist_name` | Artist's name |
| `year` | Year of creation |
| `medium` | Artistic materials or technique |
| `era` | Historical or artistic period |

### Source and Image Metadata

| Column | Description |
|---|---|
| `source` | Originating collection or institution |
| `source_record_url` | Original catalogue record URL |
| `source_host` | Catalogue website domain |
| `external_id` | Identifier assigned by the source |
| `image_url` | Remote artwork image URL |
| `image_host` | Image hosting domain |
| `width` | Image width in pixels |
| `height` | Image height in pixels |

### Rights and Licensing

| Column | Description |
|---|---|
| `rights_code` | Rights or licence identifier |
| `rights_uri` | Rights or licence information URL |
| `rights_note` | Additional rights information |

### Semantic Metadata

| Column | Description |
|---|---|
| `biblical_characters` | Associated biblical figures |
| `biblical_themes` | Associated biblical themes |
| `tags` | Descriptive metadata tags |
| `scene_slugs` | Associated biblical event labels |

### Additional Metadata

| Column | Description |
|---|---|
| `fame_score` | Source-provided artwork prominence score |
| `suitable_for_children` | Child suitability indicator |
| `content_flags` | Content-related annotations |
| `reviewed_mapping_count` | Number of reviewed mappings |
| `verified_mapping_count` | Number of verified mappings |

## Artwork Identification

| Identifier | Purpose |
|---|---|
| `artworkID` | Internal SQLite primary key |
| `artwork_slug` | Source dataset identifier |
| `title` | Human-readable artwork name |

Artwork titles are not necessarily unique. The source dataset's artwork slugs are unique and provide a more reliable identifier for associating artwork records.

## Dataset Characteristics

| Property | Count |
|---|---:|
| Total records | 5,911 |
| Unique artwork slugs | 5,911 |
| Unique titles | 4,110 |
| Unique image URLs | 5,910 |
| Records with scene labels | 5,878 |
| Records without scene labels | 33 |
| Records with multiple scene labels | 6 |

Multiple scene labels are separated by a pipe character (`|`).

## Dataset Transformation

The original dataset is retained in the `artworks_dataset` staging table.

Selected columns are then extracted and organised into the relational database tables.

| Source Column | Database Column |
|---|---|
| `title` | `artwork.title` |
| `artist_slug` | `artwork.artist` |
| `year` | `artwork.date` |
| `image_url` | `artwork.image_path` |
| `rights_uri` | `artwork.rights` |
| `scene_slugs` | `events.event` |


## Target Transformation Pipeline

```mermaid
flowchart TD
    A[Heterogeneous Source Dataset] --> B[Extraction]
    B --> C[Schema Mapping]
    C --> D[Data Standardisation]
    D --> E[Identifier Validation]
    E --> F[Canonical DataFrame]
    F --> G[database.py]
    G --> H[Relational Tables]
```

The intended transformation process includes:

- Mapping source-specific columns to canonical column names.
- Standardising data types and formats.
- Preserving or generating stable source identifiers.
- Validating required fields.
- Standardising biblical event labels.
- Preparing records for relational database insertion.

These transformations represent planned functionality and
are not fully implemented in the current module.


## Current Limitations

- Artwork associations currently rely on titles rather than unique artwork slugs.
- Multiple scene labels are not yet separated into individual events.
- Missing values require further investigation.
- Image similarity and duplicate detection have not been completed.
- Dataset rights information must be considered when acquiring and using images.
