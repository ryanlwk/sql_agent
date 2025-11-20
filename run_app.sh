#!/bin/bash
# Launch script for Exchange Rate Agent Web Interface

echo "🚀 Starting Exchange Rate Agent Web Interface..."
echo "📊 Loading dependencies..."

# Run streamlit app
uv run streamlit run app.py --server.port 8501 --server.address localhost

# Alternative: If you want to expose to network
# uv run streamlit run app.py --server.port 8501 --server.address 0.0.0.0

