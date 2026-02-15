import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import random
import os

class AISDataGenerator:
    """Generate realistic AIS vessel tracking data"""
    
    def __init__(self, num_vessels=100, days=30):
        self.num_vessels = num_vessels
        self.days = days
        self.vessels = self._create_vessels()
        
    def _create_vessels(self):
        """Create vessel fleet with realistic attributes"""
        vessel_types = ['Cargo', 'Tanker', 'Fishing', 'Passenger', 'Tug', 'Pleasure Craft']
        vessel_names = [
            'OCEAN VOYAGER', 'SEA SPIRIT', 'BLUE HORIZON', 'WAVE RIDER',
            'PACIFIC DREAM', 'ATLANTIC STAR', 'CORAL BREEZE', 'ISLAND QUEEN',
            'NORTHERN LIGHTS', 'SOUTHERN CROSS', 'EAST WIND', 'WEST CURRENT'
        ]
        
        vessels = []
        for i in range(self.num_vessels):
            vessel_type = random.choice(vessel_types)
            vessels.append({
                'mmsi': f'{random.randint(200000000, 799999999)}',
                'vessel_name': f"{random.choice(vessel_names)} {i+1}",
                'vessel_type': vessel_type,
                'length': random.randint(50, 300),
                'width': random.randint(10, 50),
                'draft': round(random.uniform(5, 15), 1),
                'max_speed': self._get_typical_speed(vessel_type)
            })
        return vessels
    
    def _get_typical_speed(self, vessel_type):
        """Get typical max speed for vessel type (knots)"""
        speeds = {
            'Cargo': (12, 20),
            'Tanker': (10, 18),
            'Fishing': (8, 15),
            'Passenger': (20, 35),
            'Tug': (10, 15),
            'Pleasure Craft': (15, 30)
        }
        min_speed, max_speed = speeds.get(vessel_type, (10, 20))
        return random.uniform(min_speed, max_speed)
    
    def generate_route(self, start_lat, start_lon, end_lat, end_lon, duration_hours):
        """Generate a realistic route between two points"""
        num_points = int(duration_hours * 12)  # Position every 5 minutes
        
        # Add some randomness to create realistic path
        lats = np.linspace(start_lat, end_lat, num_points)
        lons = np.linspace(start_lon, end_lon, num_points)
        
        # Add noise for realistic movement
        lats += np.random.normal(0, 0.01, num_points)
        lons += np.random.normal(0, 0.01, num_points)
        
        return lats, lons
    
    def generate_positions(self):
        """Generate position reports for all vessels"""
        all_positions = []
        start_date = datetime.now() - timedelta(days=self.days)
        
        # Define some interesting regions (major shipping lanes)
        regions = [
            {'name': 'North Atlantic', 'lat': (40, 60), 'lon': (-50, -10)},
            {'name': 'Mediterranean', 'lat': (30, 45), 'lon': (0, 40)},
            {'name': 'Pacific', 'lat': (-10, 30), 'lon': (120, 180)},
            {'name': 'Gulf of Mexico', 'lat': (18, 30), 'lon': (-98, -80)},
        ]
        
        for vessel in self.vessels:
            # Select a region for this vessel
            region = random.choice(regions)
            
            # Generate multiple routes over the time period
            num_routes = random.randint(2, 5)
            current_time = start_date
            
            for route_num in range(num_routes):
                # Random start and end points within region
                start_lat = random.uniform(*region['lat'])
                start_lon = random.uniform(*region['lon'])
                end_lat = random.uniform(*region['lat'])
                end_lon = random.uniform(*region['lon'])
                
                # Route duration (4-48 hours)
                duration = random.randint(4, 48)
                
                # Generate route
                lats, lons = self.generate_route(start_lat, start_lon, end_lat, end_lon, duration)
                
                # Generate positions along route
                for i, (lat, lon) in enumerate(zip(lats, lons)):
                    timestamp = current_time + timedelta(minutes=i*5)
                    
                    if timestamp > datetime.now():
                        break
                    
                    # Calculate speed (with some variation)
                    base_speed = vessel['max_speed'] * random.uniform(0.7, 1.0)
                    
                    # Simulate different behaviors
                    behavior = random.random()
                    if behavior < 0.05:  # 5% chance of being stopped
                        speed = 0
                        status = 'At anchor'
                    elif behavior < 0.15:  # 10% chance of slow speed
                        speed = base_speed * 0.3
                        status = 'Under way using engine'
                    else:
                        speed = base_speed
                        status = 'Under way using engine'
                    
                    # Calculate course (bearing between points)
                    if i < len(lats) - 1:
                        course = self._calculate_bearing(lat, lon, lats[i+1], lons[i+1])
                    else:
                        course = random.uniform(0, 360)
                    
                    # Add some noise to heading
                    heading = (course + random.uniform(-10, 10)) % 360
                    
                    position = {
                        'mmsi': vessel['mmsi'],
                        'timestamp': timestamp.isoformat(),
                        'latitude': round(lat, 6),
                        'longitude': round(lon, 6),
                        'speed': round(speed, 1),
                        'course': round(course, 1),
                        'heading': round(heading, 1),
                        'vessel_name': vessel['vessel_name'],
                        'vessel_type': vessel['vessel_type'],
                        'length': vessel['length'],
                        'width': vessel['width'],
                        'draft': vessel['draft'],
                        'status': status,
                        'destination': self._random_port()
                    }
                    
                    all_positions.append(position)
                
                current_time = timestamp
        
        return pd.DataFrame(all_positions)
    
    def _calculate_bearing(self, lat1, lon1, lat2, lon2):
        """Calculate bearing between two points"""
        lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
        
        dlon = lon2 - lon1
        x = np.sin(dlon) * np.cos(lat2)
        y = np.cos(lat1) * np.sin(lat2) - np.sin(lat1) * np.cos(lat2) * np.cos(dlon)
        
        bearing = np.degrees(np.arctan2(x, y))
        return (bearing + 360) % 360
    
    def _random_port(self):
        """Generate random port destination"""
        ports = [
            'ROTTERDAM', 'SINGAPORE', 'SHANGHAI', 'HONG KONG', 'BUSAN',
            'NINGBO', 'GUANGZHOU', 'QINGDAO', 'DUBAI', 'TIANJIN',
            'PORT KLANG', 'ANTWERP', 'XIAMEN', 'KAOHSIUNG', 'DALIAN',
            'LOS ANGELES', 'HAMBURG', 'TANJUNG PELEPAS', 'LAEM CHABANG'
        ]
        return random.choice(ports)

# Generate data
print("🌊 Generating AIS data...")
generator = AISDataGenerator(num_vessels=100, days=30)
df = generator.generate_positions()

print(f"✅ Generated {len(df):,} position reports for {generator.num_vessels} vessels")
print(f"📅 Time range: {df['timestamp'].min()} to {df['timestamp'].max()}")

# Save to different formats
print("\n💾 Saving data...")

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)

# CSV
csv_path = 'data/ais_data.csv'
df.to_csv(csv_path, index=False)
print(f"✅ CSV saved: {csv_path} ({len(df):,} records)")

# JSON (for Kafka streaming)
json_path = 'data/ais_data.json'
df.to_json(json_path, orient='records', lines=True)
print(f"✅ JSON saved: {json_path}")

# Parquet (for Spark)
parquet_path = 'data/ais_data.parquet'
df.to_parquet(parquet_path, index=False)
print(f"✅ Parquet saved: {parquet_path}")

# Sample preview
print("\n📊 Sample data:")
print(df.head(10))

# Statistics
print("\n📈 Statistics:")
print(f"Unique vessels: {df['mmsi'].nunique()}")
print(f"Date range: {(pd.to_datetime(df['timestamp'].max()) - pd.to_datetime(df['timestamp'].min())).days} days")
print(f"Avg positions per vessel: {len(df) / df['mmsi'].nunique():.0f}")
print(f"\nVessel types:")
print(df['vessel_type'].value_counts())