import pandas as pd
import json
import os

def generate_port_data():
    """Generate reference data for major world ports"""
    
    print("🏢 Generating port reference data...")
    
    # Major world ports with realistic data
    ports = [
        {'port_name': 'ROTTERDAM', 'country': 'Netherlands', 'latitude': 51.9225, 'longitude': 4.47917, 'capacity_teu': 14500000, 'max_draft': 24},
        {'port_name': 'SINGAPORE', 'country': 'Singapore', 'latitude': 1.2644, 'longitude': 103.8220, 'capacity_teu': 37200000, 'max_draft': 16},
        {'port_name': 'SHANGHAI', 'country': 'China', 'latitude': 31.2304, 'longitude': 121.4737, 'capacity_teu': 43300000, 'max_draft': 15},
        {'port_name': 'HONG KONG', 'country': 'Hong Kong', 'latitude': 22.3193, 'longitude': 114.1694, 'capacity_teu': 19600000, 'max_draft': 15},
        {'port_name': 'BUSAN', 'country': 'South Korea', 'latitude': 35.1796, 'longitude': 129.0756, 'capacity_teu': 21660000, 'max_draft': 16},
        {'port_name': 'NINGBO', 'country': 'China', 'latitude': 29.8683, 'longitude': 121.5440, 'capacity_teu': 27530000, 'max_draft': 22},
        {'port_name': 'GUANGZHOU', 'country': 'China', 'latitude': 23.1291, 'longitude': 113.2644, 'capacity_teu': 21922000, 'max_draft': 17},
        {'port_name': 'QINGDAO', 'country': 'China', 'latitude': 36.0671, 'longitude': 120.3826, 'capacity_teu': 21010000, 'max_draft': 20},
        {'port_name': 'DUBAI', 'country': 'UAE', 'latitude': 25.2048, 'longitude': 55.2708, 'capacity_teu': 15368000, 'max_draft': 16},
        {'port_name': 'TIANJIN', 'country': 'China', 'latitude': 39.0851, 'longitude': 117.2000, 'capacity_teu': 18350000, 'max_draft': 20},
        {'port_name': 'PORT KLANG', 'country': 'Malaysia', 'latitude': 2.9988, 'longitude': 101.3932, 'capacity_teu': 13580000, 'max_draft': 15},
        {'port_name': 'ANTWERP', 'country': 'Belgium', 'latitude': 51.2194, 'longitude': 4.4025, 'capacity_teu': 11100000, 'max_draft': 14},
        {'port_name': 'LOS ANGELES', 'country': 'USA', 'latitude': 33.7701, 'longitude': -118.1937, 'capacity_teu': 9460000, 'max_draft': 16},
        {'port_name': 'HAMBURG', 'country': 'Germany', 'latitude': 53.5511, 'longitude': 9.9937, 'capacity_teu': 8730000, 'max_draft': 15},
        {'port_name': 'NEW YORK', 'country': 'USA', 'latitude': 40.6895, 'longitude': -74.0447, 'capacity_teu': 7200000, 'max_draft': 15},
        {'port_name': 'MARSEILLE', 'country': 'France', 'latitude': 43.2965, 'longitude': 5.3698, 'capacity_teu': 1500000, 'max_draft': 17},
        {'port_name': 'BARCELONA', 'country': 'Spain', 'latitude': 41.3851, 'longitude': 2.1734, 'capacity_teu': 3400000, 'max_draft': 16},
        {'port_name': 'GENOA', 'country': 'Italy', 'latitude': 44.4056, 'longitude': 8.9463, 'capacity_teu': 2600000, 'max_draft': 15},
    ]
    
    df = pd.DataFrame(ports)
    
    # Add additional attributes
    df['has_container_terminal'] = True
    df['has_oil_terminal'] = df['capacity_teu'] > 10000000
    df['berths'] = (df['capacity_teu'] / 500000).astype(int)
    df['port_code'] = df['port_name'].str[:3]
    
    # Save
    os.makedirs('data/generated', exist_ok=True)
    
    csv_path = 'data/generated/ports_reference.csv'
    df.to_csv(csv_path, index=False)
    
    json_path = 'data/generated/ports_reference.json'
    df.to_json(json_path, orient='records', indent=2)
    
    print(f"✅ Generated {len(df)} port records")
    print(f"✅ Saved to {csv_path}")
    
    print("\n📊 Port statistics:")
    print(df[['port_name', 'country', 'capacity_teu', 'berths']].to_string(index=False))
    
    return df

if __name__ == "__main__":
    generate_port_data()