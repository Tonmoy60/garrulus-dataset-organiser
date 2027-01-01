# Developer Documentation

This page records implementation details for the current repository. For a concise overview and CLI quick start, see the [project README](../README.md).

## Core design

Garrulus organizes files beneath a hierarchy of **campaigns → flights → associated files**. The campaign database and ingestion logic live in `campaign_db.py`; command parsing and dispatch live in `cli/main.py`.

See the [architecture diagrams](architecture.md) for the ingestion flow, SQLite relationships, and parser boundaries.

## Parser modules

| Module | Input | Extracted information | External requirement |
|---|---|---|---|
| `parser/jpeg_parser.py` | JPEG / JPG | EXIF and image metadata | Python image/EXIF dependencies |
| `parser/tiff_parser.py` | TIFF / TIF | TIFF tags and image metadata | TIFF dependencies |
| `parser/bag_parser.py` | ROS 1 `.bag` | Bag timing, topics, message statistics, sensor information | Compatible ROS 1 Python environment |
| `parser/mp4_parser.py` | MP4 | Container and stream metadata through `ffprobe` | FFmpeg tools on PATH |

The existence of a parser module does not necessarily mean every CLI path routes that file type to it. In the current code, the CLI `parse` and `add` commands handle JPEG, TIFF, and ROS 1 bag extensions. Campaign-folder ingestion scans JPEG/TIFF files and ROS bag files. The MP4 parser is not integrated into those dispatch paths.

## Command-line reference

Run commands from the repository root:

```bash
python -m cli.main --help
python -m cli.main help
python -m cli.main help search
```

### Campaign ingestion

```bash
python -m cli.main ingest "2024-10-14_field-D-example"
python -m cli.main ingest "path/to/campaign" --tags "field-survey,drone" --description "Example campaign"
```

The ingestion command accepts optional default tags, a default description, and a JSON tagging configuration path. Inspect the command help for the current argument definitions.

### Browse campaign data

```bash
python -m cli.main list-campaigns
python -m cli.main list-flights --campaign-id "CAMPAIGN-ID"
python -m cli.main flight-details --flight-id "FLIGHT-ID"
```

### Search

```bash
python -m cli.main search --query "field"
python -m cli.main search --campaign --query "field"
python -m cli.main search --flight --query "pilot"
python -m cli.main search --sensor-search --lidar-present
python -m cli.main search --sensor-search --imu-present
```

### Parse a file

```bash
python -m cli.main parse path/to/image.jpg
python -m cli.main parse path/to/image.tiff
python -m cli.main parse path/to/data.bag
```

### Add and inspect files

```bash
python -m cli.main add path/to/image.jpg --tags "field,survey"
python -m cli.main list --limit 50 --offset 0
python -m cli.main metadata 1
```

## Database model

The SQLite schema is initialized in `CampaignDB.init_db()`. It contains:

- `campaigns`: campaign identity, name, description and location.
- `flights`: shared flight information and a reference to the parent campaign.
- `muas_flight_data`, `mavic2_flight_data`, `seeding_uas_flight_data`: flight-type-specific metadata.
- `images`: image paths, file information, camera details, tags and extracted metadata.
- `rosbags`: bag paths, duration, message count, topics, sensor types and metadata.

The database file `campaign_db.db` is tracked at the repository root. Make a backup before using commands that modify the sample database.

## Environment dependencies

Install the Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Additional tools and environments:

- **ROS 1:** required for full ROS bag processing. The parser reports an unavailable-library error when the ROS bag Python library cannot be imported.
- **FFmpeg:** install FFmpeg and ensure `ffprobe` is on PATH to use the MP4 parser directly.

## Tests and CI

Run the test suite with:

```bash
python -m pytest tests/ --tb=short
python -m pytest tests/parsers/
python -m pytest tests/cli/
```

The `clean_test_db` fixture in `tests/conftest.py` changes into a pytest temporary directory before initializing the database. CLI subprocess tests inherit that directory, which keeps test database writes out of the tracked root-level `campaign_db.db`. Some CLI tests use the checked-in `test_files/` samples and skip cases when a required sample is absent.

The project has a GitLab CI job in `.gitlab-ci.yml`; it executes pytest but currently uses `allow_failure: true`. There is no GitHub Actions workflow in this repository at present.

## Packaging note

Both `pyproject.toml` and `setup.py` are present. The package list in `pyproject.toml` includes `lib`, but no `lib` package is present in the tracked tree. Validate package builds and the `garrulus-cli` entry point before treating package installation as a supported workflow. Running `python -m cli.main` from the repository root is the documented CLI invocation.
