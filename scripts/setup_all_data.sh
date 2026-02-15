#!/bin/bash

echo "=========================================="
echo "🌊 MARITIME DATA PLATFORM - DATA SETUP"
echo "=========================================="
echo ""

# Create directories
mkdir -p data/generated
mkdir -p data/sample

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -q pandas numpy pyarrow

echo ""
echo "=========================================="
echo "Step 1: Generating AIS Vessel Data"
echo "=========================================="
python data-generation/generate_ais_data.py

echo ""
echo "=========================================="
echo "Step 2: Generating Weather Data"
echo "=========================================="
python data-generation/generate_weather_data.py

echo ""
echo "=========================================="
echo "Step 3: Generating Port Reference Data"
echo "=========================================="
python data-generation/generate_port_data.py

echo ""
echo "=========================================="
echo "✅ DATA GENERATION COMPLETE!"
echo "=========================================="
echo ""
echo "📁 Generated files:"
ls -lh data/generated/
echo ""
echo "📊 Data summary:"
echo "   AIS positions: $(wc -l < data/generated/ais_data.csv | tr -d ' ') records"
echo "   Weather points: $(wc -l < data/generated/weather_data.csv | tr -d ' ') records"  
echo "   Ports: $(wc -l < data/generated/ports_reference.csv | tr -d ' ') records"
echo ""
echo "🚀 Next steps:"
echo "   1. Review generated data: head data/generated/ais_data.csv"
echo "   2. Start Docker infrastructure: docker-compose up -d"
echo "   3. Run Kafka producer to stream data"
echo "   4. Run Spark jobs for processing"
echo ""