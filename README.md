# Garrulus Dataset Organiser

**A Python and SQLite tool for organizing and searching drone campaign data.**

Garrulus models research campaigns, flights, and associated files in a hierarchical database. Its command-line interface supports campaign ingestion, record management, and searches across flight and sensor metadata.

## Project highlights

- Organize field campaigns and flights with type-specific flight metadata.
- Extract metadata from JPEG/EXIF, TIFF, and ROS 1 bag files.
- Store campaign, flight, image, and ROS bag records in SQLite.
- Search by campaign, flight, pilot, location, and sensor configuration.
- Use CLI and parser tests to exercise core workflows.

## Supported formats

| Format | Parser | Current workflow notes |
|---|---|---|
| JPEG / JPG | `parser/jpeg_parser.py` | Supported by file parsing, adding files, and campaign ingestion |
| TIFF / TIF | `parser/tiff_parser.py` | Supported by file parsing, adding files, and campaign ingestion |
| ROS 1 bag | `parser/bag_parser.py` | Supported by file parsing, adding files, and campaign ingestion; requires a compatible ROS 1 environment for full metadata extraction |
| MP4 | `parser/mp4_parser.py` | Parser module uses external `ffprobe`; current CLI parse/add and campaign ingestion dispatch do not include `.mp4` |
| YAML | Campaign metadata workflow | Used for flight configuration and sensor metadata |

Python dependencies are listed in `requirements.txt`. FFmpeg/`ffprobe` and ROS 1 are external system dependencies for the related parsers.

## Architecture

Garrulus uses a campaign-first ingestion flow, with the CLI calling the database layer and format-specific parsers. GitHub renders the Mermaid diagrams below directly in this README.

```mermaid
flowchart TD
    A["Campaign directory"] --> B["CLI: ingest"]
    B --> C["CampaignDB ingestion workflow"]
    C --> D["Campaign and flight metadata"]
    C --> E["Discover supported files"]
    E --> F["JPEG / EXIF parser"]
    E --> G["TIFF parser"]
    E --> H["ROS 1 bag parser"]
    E -. "Parser module only; not wired into current CLI ingestion" .-> I["MP4 parser"]
    D --> J[("SQLite database")]
    F --> J
    G --> J
    H --> J
    J --> K["CLI queries and record inspection"]
```

For the database relationships and module responsibilities, see [Architecture](docs/architecture.md).

## Repository structure

```text
garrulus-dataset-organiser/
├── campaign_db.py              # SQLite schema, ingestion and query operations
├── campaign_db.db              # Tracked sample database; use caution before tests
├── cli/
│   └── main.py                 # Command-line interface
├── parser/
│   ├── jpeg_parser.py
│   ├── tiff_parser.py
│   ├── mp4_parser.py
│   └── bag_parser.py
├── tests/
│   ├── cli/
│   └── parsers/
├── docs/
│   ├── README.md
│   └── architecture.md
├── 2024-10-14_field-D-example/ # Example campaign data
├── requirements.txt
├── pyproject.toml
├── setup.py
└── .gitlab-ci.yml
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Tonmoy60/garrulus-dataset-organiser.git
cd garrulus-dataset-organiser
```

### 2. Create and activate a virtual environment

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

For MP4 metadata extraction, install FFmpeg so that `ffprobe` is available on your PATH. Full ROS bag processing requires a compatible ROS 1 installation and environment.

## CLI usage

Run commands from the repository root.

### Show help

```bash
python -m cli.main --help
python -m cli.main help search
```

### Ingest an example campaign

```bash
python -m cli.main ingest "2024-10-14_field-D-example"
```

### List campaigns and flights

```bash
python -m cli.main list-campaigns
python -m cli.main list-flights --campaign-id "CAMPAIGN-ID"
python -m cli.main flight-details --flight-id "FLIGHT-ID"
```

### Search records

```bash
python -m cli.main search --query "field"
python -m cli.main search --flight --query "pilot"
python -m cli.main search --sensor-search --lidar-present
```

### Parse a supported file

```bash
python -m cli.main parse path/to/image.jpg
python -m cli.main parse path/to/image.tiff
python -m cli.main parse path/to/sensor-data.bag
```

## Tests

Install the test runner if needed:

```bash
python -m pip install pytest pytest-cov
```

Run the tests:

```bash
python -m pytest tests/ --tb=short
python -m pytest tests/parsers/
python -m pytest tests/cli/
```

**Test database isolation:** the `clean_test_db` fixture now changes into a pytest temporary directory before initializing `CampaignDB`. CLI subprocess tests inherit that working directory, so their database operations stay outside the tracked root-level `campaign_db.db`. The sample database remains a tracked project file; do not use it as a disposable test database.

Some CLI tests refer to a `test_files/` directory and skip when their sample files are absent. No test pass count or coverage percentage is claimed here.

## CI

The repository includes a GitLab CI configuration in `.gitlab-ci.yml`. It runs pytest, but the job currently sets `allow_failure: true`, so a failed test job does not fail the pipeline. There is no GitHub Actions workflow in the current repository.

## Limitations and setup notes

- ROS 1 libraries are required for full ROS bag metadata extraction.
- MP4 parsing depends on `ffprobe`; the current CLI and campaign ingestion extension filters do not route MP4 files to that parser.
- The packaging metadata in `pyproject.toml` lists a `lib` package that is not present in the tracked repository tree. Validate package installation before relying on the declared console-script entry point; running the CLI as `python -m cli.main` from the repository root is the documented route here.
- The root-level SQLite database is tracked. Review its records and the sample campaign metadata for private flight details before sharing or redistributing copies.

## Project documentation

- [Developer documentation](docs/README.md)
- [Architecture and database relationships](docs/architecture.md)
- [Project presentation](PROJECT_PRESENTATION.md)
- [Test guidance](tests/README.md)

## Team project context

Garrulus was developed as a collaborative university project around drone-data organization and metadata management. Existing source code, examples, tests, and team presentation materials are retained.

---

**Repository:** [Tonmoy60/garrulus-dataset-organiser](https://github.com/Tonmoy60/garrulus-dataset-organiser)
