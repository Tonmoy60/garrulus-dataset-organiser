# Garrulus Dataset Organiser

**Organise and search heterogeneous drone campaign data through a Python command-line interface, metadata parsers, and an SQLite database.**

Garrulus is a team project for managing drone imagery and related flight data. It models information hierarchically as campaigns, flights, and associated files, and extracts metadata from supported media and sensor formats.

## Project highlights

- **Campaign and flight organisation:** ingest campaign folders and manage campaign/flight records.
- **Metadata extraction:** parser modules for JPEG, TIFF, MP4, and ROS bag files.
- **SQLite persistence:** store campaign, flight, file, and extracted metadata records.
- **Command-line workflows:** ingest, list, search, inspect, and manage stored records.
- **Test suite:** parser and CLI test areas, with sample files for testing.
- **Drone-data context:** sample campaign structure includes DJI H20T and Parrot Sequoia-related data.

## Supported formats and dependencies

| Data | Project component | Notes |
|---|---|---|
| JPEG / JPG | `parser/jpeg_parser.py` | Image metadata / EXIF parsing |
| TIFF / TIF | `parser/tiff_parser.py` | TIFF and multispectral metadata |
| MP4 | `parser/mp4_parser.py` | Video metadata; FFmpeg/ffprobe is documented as an external dependency |
| ROS 1 bag | `parser/bag_parser.py` | Requires a ROS 1 environment for full bag processing |
| YAML | Campaign metadata handling | Used by the campaign database workflow |

Core Python dependencies are listed in `requirements.txt`. The package metadata in `pyproject.toml` also defines optional development, documentation, and ROS extras. Review those files when setting up a specific environment.

## Architecture

```text
Campaign folders
      |
      v
Campaign database / ingestion workflow
      |
      +----> File-type parsers
      |         +-- JPEG / EXIF
      |         +-- TIFF
      |         +-- MP4
      |         +-- ROS 1 bag
      |
      v
SQLite database
      |
      v
CLI queries and record inspection
```

The main components are:

| Path | Responsibility |
|---|---|
| `campaign_db.py` | Campaign database, ingestion and database operations |
| `cli/main.py` | Command-line interface |
| `parser/base_parser.py` | Shared parser base |
| `parser/jpeg_parser.py` | JPEG metadata parser |
| `parser/tiff_parser.py` | TIFF metadata parser |
| `parser/mp4_parser.py` | MP4 metadata parser |
| `parser/bag_parser.py` | ROS bag metadata parser |
| `tests/` | CLI and parser test suite |
| `test_files/` | Parser test/sample files |
| `docs/README.md` | Additional project documentation |
| `PROJECT_PRESENTATION.md` | Project presentation and architecture overview |
| `pyproject.toml`, `setup.py` | Python package/build configuration |
| `.gitlab-ci.yml` | GitLab CI test pipeline configuration |

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Tonmoy60/garrulus-dataset-organiser.git
cd garrulus-dataset-organiser
```

### 2. Create a virtual environment

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Some capabilities require external system software:

- **ROS bag parsing:** the project documentation identifies ROS 1 as a prerequisite. Install and source a compatible ROS 1 environment separately.
- **MP4 metadata:** install FFmpeg so that `ffprobe` is available on your PATH.

The repository also contains `pyproject.toml` and `setup.py` for package installation. The CLI entry point is declared as `garrulus-cli`; if you install the package, use the package configuration appropriate to your environment.

## CLI usage

The CLI is implemented in `cli/main.py`. Run it from the repository root with:

```bash
python -m cli.main --help
```

### Ingest a campaign folder

```bash
python -m cli.main ingest "2024-10-14_field-D-example"
```

Optional tags and description can be supplied:

```bash
python -m cli.main ingest "2024-10-14_field-D-example" --tags "field-survey,drone" --description "Example field campaign"
```

### List campaigns

```bash
python -m cli.main list-campaigns
```

### List flights for a campaign

```bash
python -m cli.main list-flights --campaign-id "CAMPAIGN-ID"
```

### Inspect a flight

```bash
python -m cli.main flight-details --flight-id "FLIGHT-ID"
```

### Search stored records

```bash
python -m cli.main search --query "field"
python -m cli.main search --flight --query "pilot"
python -m cli.main search --sensor-search --lidar-present
```

For all available options, run `python -m cli.main help` or `python -m cli.main help search`.

## Run the tests

Install the development test dependency if it is not already available:

```bash
python -m pip install pytest pytest-cov
```

Run the test suite:

```bash
python -m pytest tests/ --tb=short
```

Run parser tests or CLI tests separately:

```bash
python -m pytest tests/parsers/
python -m pytest tests/cli/
```

The repository contains test directories for these areas. Test results should be generated in the environment where the project is run; no current pass count or coverage percentage is claimed here.

## Sample data

The repository includes an example campaign under `2024-10-14_field-D-example/` and parser samples under `test_files/`. These help illustrate the expected input formats and support local testing.

The root-level `campaign_db.db` is a tracked SQLite database file. Treat it as project/sample state: back it up before running operations that modify records, and avoid committing private or sensitive flight metadata.

## Project documentation

- [Additional documentation](docs/README.md)
- [Project presentation](PROJECT_PRESENTATION.md)
- [Python package configuration](pyproject.toml)
- [Test guidance](tests/README.md)

## Known environment considerations

- ROS 1 bag support depends on a compatible ROS 1 installation and its Python libraries.
- MP4 metadata extraction depends on the external `ffprobe` executable.
- The CI configuration in this repository is GitLab CI (`.gitlab-ci.yml`); it is not a GitHub Actions workflow.
- Some package metadata still contains placeholder `yourusername` URLs. The GitHub repository URL is `https://github.com/Tonmoy60/garrulus-dataset-organiser`.

## Project context

Garrulus was developed as a collaborative university project around drone-data organisation and metadata management. The repository retains the original project code, examples, tests, and presentation materials.

---

**Repository:** [Tonmoy60/garrulus-dataset-organiser](https://github.com/Tonmoy60/garrulus-dataset-organiser)
