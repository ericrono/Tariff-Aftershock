#!/bin/bash
# Yale Budget Lab Tariff Analysis - Unix/Mac Shell Script
# This script runs the complete analysis pipeline

echo "================================================================================"
echo "YALE BUDGET LAB TARIFF ANALYSIS"
echo "================================================================================"
echo ""

echo "Step 1: Testing Environment..."
echo "--------------------------------------------------------------------------------"
python3 test_environment.py
if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: Environment test failed. Please install required packages:"
    echo "  pip3 install -r requirements.txt"
    exit 1
fi

echo ""
echo "Step 2: Running Main Analysis..."
echo "--------------------------------------------------------------------------------"
python3 tariff_analysis.py
if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: Analysis failed. Check error messages above."
    exit 1
fi

echo ""
echo "================================================================================"
echo "ANALYSIS COMPLETE!"
echo "================================================================================"
echo ""
echo "Generated Files:"
echo "  - 8 PNG visualizations (fig1-fig8)"
echo "  - 7 CSV data exports (output_*.csv)"
echo ""
echo "Next Steps:"
echo "  1. Review the PNG files for visualizations"
echo "  2. Open CSV files in Excel for detailed data"
echo "  3. Check extensions.md for advanced features"
echo ""
