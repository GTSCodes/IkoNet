
# IkoNet

IkoNet is a machine learning project exploring the relationships between Christian artwork, biblical events and scripture through computer vision and natural language processing.

## Objectives

Develop an event-based semantic retrieval system capable of:

- Identifying biblical events depicted in artwork.
- Retrieving relevant scripture from artwork images.
- Retrieving relevant artwork from biblical references or natural-language queries.

## Development Status

**Current stage: Data Acquisition and Organisation**

- Dataset ingestion and preprocessing.
- Relational database construction.
- Artwork and biblical event associations.
- Image inspection and dataset validation.

Model training and inference are planned for subsequent development stages.

## Technology Stack

- Python
- Pandas
- SQLite
- SQLAlchemy
- Pillow

## Getting Started

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

Follow the [setup guide](docs/setup.md) to initialise the database.

## Documentation

See the [technical documentation](docs/README.md) for system architecture, database schemas, dataset organisation and individual module references.
