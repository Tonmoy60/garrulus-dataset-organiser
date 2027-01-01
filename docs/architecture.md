# Architecture

Garrulus is organized around a campaign-first workflow. The command-line interface calls the campaign/database layer, which reads flight metadata, discovers supported files, invokes metadata parsers, and stores searchable records in SQLite.

## Data flow

```mermaid
flowchart TD
    A["Campaign directory"] --> B["CLI: ingest"]
    B --> C["CampaignDB ingestion workflow"]
    C --> D["Campaign and flight metadata"]
    C --> E["Discover media and sensor files"]
    E --> F["JPEG parser"]
    E --> G["TIFF parser"]
    E --> H["ROS 1 bag parser"]
    E -. "Parser module exists; not wired into current CLI ingestion" .-> I["MP4 parser"]
    D --> J[("SQLite database")]
    F --> J
    G --> J
    H --> J
    J --> K["CLI: list, search, details, metadata"]
```

The MP4 parser uses the external `ffprobe` executable. The current CLI's `parse` and `add` commands and the campaign folder ingestion path do not include `.mp4` in their supported extension dispatch, so MP4 support should be treated as a parser module rather than an end-to-end CLI workflow.

## Storage model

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

The schema is initialized by `CampaignDB.init_db()` in `campaign_db.py`. Flight-specific detail tables store fields that vary by platform type.

## Main modules

| Module | Responsibility |
|---|---|
| `cli/main.py` | CLI argument parsing and command dispatch |
| `campaign_db.py` | Campaign/flight ingestion, SQLite schema, persistence and queries |
| `parser/jpeg_parser.py` | JPEG/EXIF metadata |
| `parser/tiff_parser.py` | TIFF metadata |
| `parser/bag_parser.py` | ROS 1 bag metadata; gracefully reports when ROS bag libraries are unavailable |
| `parser/mp4_parser.py` | Video metadata through `ffprobe` |
| `tests/` | Pytest CLI and parser tests |

