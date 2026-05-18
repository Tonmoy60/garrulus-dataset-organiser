# Garrulus Dataset Organiser

A comprehensive drone dataset management system that handles multiple flight types (MUAS, Mavic2, Sequoia UAS) with hierarchical organization, advanced search capabilities, and comprehensive metadata extraction.

## 🚀 Features

### Core Functionality
- **Hierarchical Organization**: Campaigns → Flights → Data (Images, ROS Bags, Metadata)
- **Multiple Flight Types**: Support for MUAS, Mavic2, and Sequoia UAS flights
- **Advanced Search Library**: Python library for complex dataset queries
- **Comprehensive Metadata Extraction**: 
  - EXIF data from images
  - ROS 1 bag file metadata (duration, topics, sensor types, message counts)
  - Multispectral camera data
- **Type-Specific Data Storage**: Separate tables for each flight type with exact YAML schema mapping
- **Dual Interface**: CLI and Python library for different use cases

### Supported Data Types
- **Images**: JPEG (DJI H20T), TIFF (Parrot Sequoia multispectral)
- **Videos**: MP4 files
- **Sensor Data**: ROS 1 bag files
- **Metadata**: YAML files

### Camera Support
- **DJI H20T**: RGB camera with zoom capabilities
- **Parrot Sequoia**: Multispectral camera (RED, GREEN, NIR, REG bands)
- **Generic**: Support for other camera types via metadata extraction

## Installation

1. **Clone the repository:**
```bash
git clone git@git.inf.h-brs.de:sdp-ss2025/brennan/garrulus-dataset-organiser.git
cd garrulus-dataset-organiser
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```





## Quick Start

### Using the CLI Interface

**Ingest a campaign:**
```bash
python3 campaign_db.py ingest "2024-10-14_field-D-example"
```

**List campaigns:**
```bash
python3 campaign_db.py list-campaigns
```

**Get flight details:**
```bash
python3 campaign_db.py flight-details --flight-id "FLIGHT-ID"
```

### Using the Python Search Library

```python
from lib import search_images, search_rosbags, search_files

# Find all images
images = search_images()

# Search images with specific criteria
h20t_images = search_images(h20t_orientation='Horizontal')

# Search ROS bags with sensors
rosbags = search_rosbags(sensors=['IMU', 'lidar'])

# Cross-data-type search
all_files = search_files(h20t_orientation='Horizontal')
```

**Run comprehensive search examples:**
```bash
python3 lib/search_examples.py
```

## Advanced Search Examples

**List campaigns:**
```bash
python3 campaign_db.py list-campaigns
```

**Search flights:**
```bash
python3 campaign_db.py list-flights --flight-type "muas"
```

**Python library searches:**
```python
from lib import search_images, search_rosbags, search_files

# Search images
images = search_images(h20t_orientation="Horizontal")

# Search ROS bags
rosbags = search_rosbags(sensors=["IMU", "lidar"])

# Search all files
files = search_files(date_from="2024-10-14", date_to="2024-10-14")
```

## Project Structure

```
garrulus-dataset-organiser/
├── Core System
│   ├── campaign_db.py          # Main database management
│   ├── campaign_db.db          # SQLite database
│
├── Python Search Library
│   └── lib/
│       ├── search_engine.py    # Core search functionality
│       ├── data_types.py       # Data type definitions & enums
│       ├── search_examples.py  # Comprehensive usage examples
│       └── README.md           # Library documentation
│
├── File Parsers
│   └── parser/
│       ├── base_parser.py      # Abstract base parser class
│       ├── jpeg_parser.py      # JPEG/EXIF metadata extraction
│       ├── tiff_parser.py      # TIFF multispectral metadata
│       ├── mp4_parser.py       # MP4 video metadata
│       └── bag_parser.py       # ROS bag file metadata
│
├── CLI Interface
│   └── cli/
│       └── main.py             # Command-line interface
│
├── Test Suite
│   └── tests/
│       ├── cli/                # CLI functionality tests
│       └── parsers/            # Parser validation tests
│
├── Sample Data
│   ├── 2024-10-14_field-D-example/  # drone campaign data
│      └── drone-imagery/
│          ├── flight_m300_8_default-altitude-30m/
│          │   ├── dji-h20t/        # DJI H20T images
│          │   ├── parrot-sequoia/  # Multispectral TIFF files
│          │   └── rosbags/         # ROS bag files
│          ├── flight_mavic-2-pro_41_gcp_search/
│          └── flight_suas_5_first-test/
│   
│
└── Configuration
├── requirements.txt        # Python dependencies
    ├── setup.py               # Package setup
    ├── .gitlab-ci.yml         # CI/CD pipeline
```

## Database Schema

The system creates type-specific tables that exactly mirror your YAML schemas:

- **campaigns**: Root level campaign information
- **flights**: Common flight information for all types
- **muas_flight_data**: MUAS-specific flight data
- **mavic2_flight_data**: Mavic2-specific flight data  
- **seeding_uas_flight_data**: Sequoia UAS-specific flight data
- **images**: All image files with extracted metadata
- **rosbags**: All ROS bag files with extracted metadata


### Data Classification
- **Data Types**: IMAGE, VIDEO, ROSBAG, METADATA, FLIGHT_DATA, CAMPAIGN_DATA
- **File Types**: JPEG, TIFF, MP4, BAG, YAML
- **Sensor Types**: RGB_CAMERA, THERMAL_CAMERA, MULTISPECTRAL_CAMERA, LIDAR, IMU, GPS, etc.

##  Testing

The project includes a comprehensive test suite with 31 tests:

```bash
# Run all tests
python3 -m pytest tests/ --tb=short --maxfail=5

# Run specific test categories
python3 -m pytest tests/parsers/  # Parser tests
python3 -m pytest tests/cli/      # CLI tests
```

##  CI/CD Pipeline

The project includes a GitLab CI/CD pipeline that:
- Runs on Python 3.10
- Installs all dependencies
- Executes the complete test suite
- Validates code quality

## ROS Bag Processing

**Note**: ROS bag processing requires ROS 1 installation. The system gracefully handles missing ROS 1 libraries and will skip bag file processing if not available.


## Troubleshooting

### ROS Bag Processing Issues
If you encounter import errors related to ROS libraries:
1. **Expected behavior**: ROS bag processing requires ROS 1 installation
2. **System handles gracefully**: Other functionality (images, database) works normally
3. **Install ROS 1**: For full functionality, install ROS 1 packages separately

### File Format Warnings
Some "File format not recognized" warnings are normal and don't affect functionality. The system gracefully handles files it can't parse and continues processing.


## 🤝 Contribution

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test your changes
5. Submit a pull request

---