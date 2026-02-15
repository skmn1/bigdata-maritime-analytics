# Big Data Maritime Analytics Platform

A comprehensive big data platform for real-time maritime vessel tracking and weather analysis. This project generates synthetic AIS (Automatic Identification System) vessel data, weather data, and port information, providing a realistic dataset for big data processing and analytics workflows.

## Project Overview

This platform simulates maritime operations with:
- **100 vessels** operating in major shipping lanes
- **110,000+ position reports** tracking vessel movements
- **Weather data** covering global shipping regions
- **Port information** with realistic maritime locations
- Multiple data formats: CSV, JSON, and Parquet

## Data Generation

### Vessel Tracking Data (AIS)
- MMSI numbers and vessel identifiers
- Position data (latitude, longitude, timestamp)
- Navigation parameters (speed, course, heading)
- Vessel specifications (length, width, draft, type)
- Operational status and destinations

Generate with:
```bash
python scripts/generate_ais_data.py
```

**Output:**
- `data/ais_data.csv` - 109K+ position records
- `data/ais_data.json` - JSON lines format for streaming
- `data/ais_data.parquet` - Columnar format for Spark/Hadoop

### Weather Data
- Global weather grid (-60°S to 70°N, 360° longitude)
- Temperature, wind speed/direction, pressure, humidity
- Wave height and sea surface temperature
- Visibility and weather conditions
- 6-hour intervals for 30-day period

Generate with:
```bash
python scripts/generate_weather_data.py
```

**Output:**
- `data/weather_data.csv` - Complete weather grid
- `data/weather_data.json` - JSON lines format
- `data/weather_data.parquet` - Columnar format

### Port Data
- Major ports worldwide
- Location coordinates
- Port characteristics and facilities

Generate with:
```bash
python scripts/generate_port_data.py
```

## Quick Start

### Prerequisites
- Python 3.8+
- pandas
- numpy

### Installation

1. Clone the repository:
```bash
git clone https://github.com/skmn1/bigdata-maritime-analytics.git
cd bigdata-maritime-analytics
```

2. Install dependencies:
```bash
pip install pandas numpy
```

3. Generate all data:
```bash
cd scripts
bash setup_all_data.sh
```

Or generate individually:
```bash
python scripts/generate_ais_data.py
python scripts/generate_weather_data.py
python scripts/generate_port_data.py
```

## Project Structure

```
maritime-platform-big-data/
├── scripts/                          # Data generation scripts
│   ├── generate_ais_data.py         # Vessel tracking data
│   ├── generate_weather_data.py     # Weather forecasts
│   ├── generate_port_data.py        # Port information
│   └── setup_all_data.sh            # Batch generation
├── data/                            # Generated data (gitignored)
│   ├── ais_data.csv
│   ├── ais_data.json
│   ├── ais_data.parquet
│   ├── weather_data.csv
│   ├── weather_data.json
│   ├── weather_data.parquet
│   ├── ports_data.csv
│   ├── ports_data.json
│   └── ports_data.parquet
├── ais_sample.json                  # Sample data file
├── README.md                        # This file
├── .gitignore                       # Git ignore rules
└── requirements.txt                 # Python dependencies
```

## Data Schemas

### AIS Position Data
```
mmsi              - Maritime Mobile Service Identity (vessel ID)
timestamp         - Position report timestamp (ISO 8601)
latitude          - Geographic latitude (-90 to 90)
longitude         - Geographic longitude (-180 to 180)
speed             - Speed over ground (knots)
course            - Course over ground (degrees 0-360)
heading           - Magnetic heading (degrees 0-360)
vessel_name       - Vessel name
vessel_type       - Type (Cargo, Tanker, Fishing, etc.)
length            - Vessel length (meters)
width             - Vessel beam/width (meters)
draft             - Vessel draft (meters)
status            - Navigation status (anchored, underway, etc.)
destination       - Port destination
```

### Weather Data
```
latitude          - Grid point latitude
longitude         - Grid point longitude
timestamp         - Forecast timestamp (ISO 8601)
temperature       - Air temperature (°C)
wind_speed        - Wind speed (knots)
wind_direction    - Wind direction (degrees 0-360)
pressure          - Atmospheric pressure (hPa)
humidity          - Relative humidity (%)
weather_condition - Condition type (Clear, Clouds, Rain, etc.)
description       - Detailed description
wave_height       - Significant wave height (meters)
sea_surface_temp  - Sea surface temperature (°C)
visibility        - Visibility (kilometers)
```

## Use Cases

- **Real-time vessel tracking and monitoring**
- **Maritime traffic pattern analysis**
- **Weather impact on shipping routes**
- **Port congestion prediction**
- **Fuel efficiency optimization**
- **Risk assessment and collision avoidance**
- **Supply chain visibility**

## Technologies

- **Data Generation**: Python with Pandas, NumPy
- **Data Formats**: CSV, JSON (lines), Apache Parquet
- **Big Data Processing**: Apache Spark, Hadoop (compatible)
- **Streaming**: Kafka-ready (JSON lines format)
- **Database**: Compatible with any data warehouse

## Performance

- AIS Data: ~110K records per month per 100 vessels
- Weather Data: ~4K records per time period (6-hour interval grid)
- Generation Time: < 5 minutes for 30-day period
- Total Dataset: ~50 MB CSV / ~30 MB Parquet

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Contact

For questions or issues, please open an issue on GitHub.

## Acknowledgments

- AIS data generation based on realistic maritime operational patterns
- Weather models based on geographic latitude-temperature relationships
- Port data from major international shipping hubs
