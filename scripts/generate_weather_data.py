#!/usr/bin/env python3
"""
Generate synthetic weather data for maritime platform testing
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import random

def generate_synthetic_weather(num_records=1000):
    """
    Generate synthetic weather data for maritime zones
    
    Args:
        num_records: Number of weather records to generate
    
    Returns:
        DataFrame with synthetic weather data
    """
    
    # Define maritime zones (latitude, longitude centers)
    zones = [
        {"name": "North Sea", "lat": 55.0, "lon": 4.0},
        {"name": "Baltic Sea", "lat": 58.0, "lon": 19.0},
        {"name": "Mediterranean", "lat": 40.0, "lon": 15.0},
        {"name": "Atlantic Ocean", "lat": 45.0, "lon": -10.0},
        {"name": "English Channel", "lat": 50.0, "lon": 0.0}
    ]
    
    weather_data = []
    start_time = datetime.now() - timedelta(days=30)
    
    for i in range(num_records):
        zone = random.choice(zones)
        
        # Generate timestamp (distributed over last 30 days)
        random_minutes = random.randint(0, 30 * 24 * 60)
        timestamp = start_time + timedelta(minutes=random_minutes)
        
        # Generate weather parameters
        record = {
            'weather_id': i + 1,
            'zone_name': zone['name'],
            'latitude': zone['lat'] + random.uniform(-2, 2),
            'longitude': zone['lon'] + random.uniform(-2, 2),
            'timestamp': timestamp.isoformat(),
            
            # Temperature (°C) - varies by zone
            'temperature': round(random.uniform(5, 25), 1),
            
            # Wind speed (knots) - follows realistic distribution
            'wind_speed': round(random.uniform(0, 40), 1),
            
            # Wind direction (degrees)
            'wind_direction': random.randint(0, 359),
            
            # Wave height (meters)
            'wave_height': round(random.uniform(0.5, 8.0), 1),
            
            # Atmospheric pressure (hPa)
            'pressure': round(random.uniform(980, 1030), 1),
            
            # Humidity (%)
            'humidity': random.randint(60, 95),
            
            # Visibility (nautical miles)
            'visibility': round(random.uniform(1, 20), 1),
            
            # Weather condition
            'condition': random.choice([
                'Clear', 'Partly Cloudy', 'Cloudy', 'Rain', 
                'Storm', 'Fog', 'Drizzle'
            ]),
            
            # Sea state (0-9 scale)
            'sea_state': random.randint(0, 9)
        }
        
        weather_data.append(record)
    
    df = pd.DataFrame(weather_data)
    
    # Sort by timestamp
    df = df.sort_values('timestamp').reset_index(drop=True)
    
    return df


def save_to_csv(df, filename='data/weather_data.csv'):
    """Save weather data to CSV file"""
    df.to_csv(filename, index=False)
    print(f"✅ Saved {len(df)} weather records to {filename}")


def save_to_json(df, filename='data/weather_data.json'):
    """Save weather data to JSON file"""
    df.to_json(filename, orient='records', indent=2)
    print(f"✅ Saved {len(df)} weather records to {filename}")


def generate_zone_statistics(df):
    """Generate statistics by zone"""
    print("\n📊 Weather Statistics by Zone:")
    print("=" * 70)
    
    for zone in df['zone_name'].unique():
        zone_data = df[df['zone_name'] == zone]
        
        print(f"\n{zone}:")
        print(f"  Records: {len(zone_data)}")
        print(f"  Avg Temperature: {zone_data['temperature'].mean():.1f}°C")
        print(f"  Avg Wind Speed: {zone_data['wind_speed'].mean():.1f} knots")
        print(f"  Avg Wave Height: {zone_data['wave_height'].mean():.1f}m")
        print(f"  Most Common: {zone_data['condition'].mode()[0]}")


def main():
    """Main execution"""
    print("🌊 Maritime Weather Data Generator")
    print("=" * 50)
    
    # Generate data
    num_records = 1000
    print(f"\n🔄 Generating {num_records} weather records...")
    
    df = generate_synthetic_weather(num_records)
    
    # Display sample
    print("\n📋 Sample Records:")
    print(df.head(10))
    
    # Save to files
    print("\n💾 Saving data...")
    save_to_csv(df)
    save_to_json(df)
    
    # Generate statistics
    generate_zone_statistics(df)
    
    print("\n" + "=" * 50)
    print("✅ Weather data generation complete!")
    print(f"📁 Files created:")
    print("   - data/weather_data.csv")
    print("   - data/weather_data.json")


if __name__ == "__main__":
    main()