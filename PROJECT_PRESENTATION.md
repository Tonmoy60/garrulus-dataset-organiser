# Garrulus Dataset Organiser
## Project presentation

A concise, implementation-aligned presentation of the current repository. Feature claims and examples below are based on the tracked source code and project files.

---

## Slide 1 - Project overview

**Garrulus Dataset Organiser**

A Python command-line application for organizing drone research campaigns, flight records, and associated data files.

**Core technologies**
- Python
- SQLite
- JPEG/EXIF and TIFF metadata parsing
- ROS 1 bag metadata parsing
- YAML-based flight metadata
- pytest

**Repository:** [Tonmoy60/garrulus-dataset-organiser](https://github.com/Tonmoy60/garrulus-dataset-organiser)

## Slide 2 - The problem

Drone field campaigns produce files from different flights, cameras, and sensors. Organizing these files only through folders makes it difficult to keep flight context and sensor metadata together.

Garrulus addresses this by storing a structured relationship between:

- **Campaigns** - a field study or data collection campaign.
- **Flights** - individual missions within a campaign.
- **Files** - image and ROS bag records associated with each flight.
- **Metadata** - campaign, flight, camera, and sensor details that support discovery.

## Slide 3 - Project objectives

The implemented project focuses on:

1. Ingesting a campaign folder and its flight information.
2. Extracting metadata from supported image and sensor-data formats.
3. Persisting campaign, flight, image, and ROS bag information in SQLite.
4. Searching campaign and flight records, including selected sensor configuration fields.
5. Providing CLI commands to inspect and manage stored records.

## Slide 4 - High-level architecture

```mermaid
flowchart TD
    A["Campaign folder"] --> B["CLI"]
    B --> C["CampaignDB ingestion"]
    C --> D["Campaign and flight metadata"]
    C --> E["File discovery"]
    E --> F["JPEG / EXIF parser"]
    E --> G["TIFF parser"]
    E --> H["ROS 1 bag parser"]
    E -. "Parser module exists; not connected to ingestion dispatch" .-> I["MP4 parser"]
    D --> J[("SQLite")]
    F --> J
    G --> J
    H --> J
    J --> K["CLI listing, search and inspection"]
```

The main implementation boundary is between the CLI in `cli/main.py`, database and ingestion logic in `campaign_db.py`, and format-specific parser modules under `parser/`.

## Slide 5 - Data model

```mermaid
erDiagram
    CAMPAIGNS ||--o{ FLIGHTS : contains
    FLIGHTS ||--o| MUAS_FLIGHT_DATA : has
    FLIGHTS ||--o| MAVIC2_FLIGHT_DATA : has
    FLIGHTS ||--o| SEEDING_UAS_FLIGHT_DATA : has
    FLIGHTS ||--o{ IMAGES : contains
    FLIGHTS ||--o{ ROSBAGS : contains
    CAMPAIGNS {
        string id PK
        string name
        string description
        string location
    }
    FLIGHTS {
        string id PK
        string campaign_id FK
        string flight_type
        string flight_number
        string pilot
        string date
        string location
        string takeoff_time
    }
    IMAGES {
        integer id PK
        string flight_id FK
        string file_path
        string file_type
        string camera_type
        string metadata
    }
    ROSBAGS {
        integer id PK
        string flight_id FK
        string file_path
        real duration
        integer message_count
        string topics
        string metadata
    }
```

Flight-specific tables hold metadata for MUAS, Mavic2, and Seeding UAS records. The SQLite schema is initialized by `CampaignDB.init_db()` in `campaign_db.py`.

## Slide 6 - Metadata parsing

| Input | Parser | Notes |
|---|---|---|
| JPEG / JPG | `parser/jpeg_parser.py` | Extracts image and EXIF metadata |
| TIFF / TIF | `parser/tiff_parser.py` | Extracts TIFF metadata |
| ROS 1 bag | `parser/bag_parser.py` | Extracts bag timing, topics, message statistics, and sensor metadata when ROS 1 libraries are available |
| MP4 | `parser/mp4_parser.py` | Uses external `ffprobe`; not currently wired into CLI or campaign-ingestion extension dispatch |
| YAML | Campaign metadata workflow | Supplies flight and sensor configuration metadata |

Full ROS bag processing requires a compatible ROS 1 environment. MP4 parser execution requires FFmpeg's `ffprobe` executable on PATH.

## Slide 7 - Command-line workflow

Run commands from the repository root.

### Ingest a campaign

```bash
python -m cli.main ingest "2024-10-14_field-D-example"
```

### Browse campaign data

```bash
python -m cli.main list-campaigns
python -m cli.main list-flights --campaign-id "CAMPAIGN-ID"
python -m cli.main flight-details --flight-id "FLIGHT-ID"
```

### Search by text or sensor configuration

```bash
python -m cli.main search --query "field"
python -m cli.main search --flight --query "pilot"
python -m cli.main search --sensor-search --lidar-present
```

### Parse a supported file

```bash
python -m cli.main parse path/to/image.jpg
python -m cli.main parse path/to/image.tiff
python -m cli.main parse path/to/data.bag
```

## Slide 8 - Repository structure

```text
garrulus-dataset-organiser/
├── campaign_db.py
├── campaign_db.db
├── cli/
│   └── main.py
├── parser/
│   ├── jpeg_parser.py
│   ├── tiff_parser.py
│   ├── mp4_parser.py
│   └── bag_parser.py
├── tests/
│   ├── cli/
│   └── parsers/
├── test_files/
├── docs/
│   ├── README.md
│   └── architecture.md
├── requirements.txt
├── pyproject.toml
├── setup.py
└── .gitlab-ci.yml
```

## Slide 9 - Tests and continuous integration

The repository includes pytest test areas for:

- CLI operations and invalid inputs.
- JPEG metadata parsing.
- TIFF metadata parsing.
- MP4 parser behavior.
- ROS 1 bag parser behavior, including mocked cases when ROS libraries are unavailable.

Run the suite with:

```bash
python -m pytest tests/ --tb=short
```

The `clean_test_db` fixture uses a pytest temporary working directory so CLI subprocess tests do not write to the tracked root-level sample database.

The repository uses GitLab CI in `.gitlab-ci.yml`. The current pipeline job runs pytest but sets `allow_failure: true`, so a failing job does not block the pipeline. There is no GitHub Actions workflow in the current repository.

## Slide 10 - Environment and current limitations

- ROS 1 libraries are needed for full ROS bag metadata extraction.
- MP4 metadata parsing depends on `ffprobe`, and the MP4 parser is not integrated into current CLI or campaign-ingestion extension dispatch.
- The package configuration lists a `lib` package that is not present in the tracked repository tree. Validate package builds and the declared console-script entry point before relying on installation through packaging metadata.
- Performance, memory, throughput, compression, and search-latency benchmarks are not included in the repository.
- Test coverage percentage has not been verified.
- Package metadata declares an MIT license; verify a corresponding LICENSE file and ownership permissions before redistribution.

## Slide 11 - Potential applications

The data model and search functions are relevant to workflows such as:

- Finding imagery collected by a particular flight or camera configuration.
- Locating ROS bag records with selected sensor availability.
- Keeping flight context attached to images and sensor files.
- Reviewing datasets across multiple research campaigns.

These are intended use cases; no quantified operational time savings or production deployment is claimed.

## Slide 12 - Future development

Potential improvements include:

1. Integrate MP4 parsing into campaign ingestion and CLI file handling.
2. Keep test databases and all destructive test state in temporary locations.
3. Make CI fail when tests fail and remove runner-specific assumptions.
4. Resolve the packaging configuration and provide a verified installation path.
5. Add measured performance benchmarks and reproducible test coverage reports.
6. Review tracked sample database and flight metadata for privacy before public distribution.
7. Add a small end-to-end demo with safe, redistributable sample data.

---

## Project links

- [Repository](https://github.com/Tonmoy60/garrulus-dataset-organiser)
- [README and setup guide](README.md)
- [Architecture diagrams](docs/architecture.md)
- [Developer documentation](docs/README.md)
- [Tests](tests/)
