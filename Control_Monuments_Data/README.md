# Monument Data Merger - NAD27 and NAD83

## Overview
This tool merges monument data from NAD27 and NAD83 Excel files, combining multiple epochs for each monument into a single row.

## Files Created
- **merge_monuments.py** - Main Python script that performs the merge
- **merge_monuments.bat** - Batch file to easily run the merger
- **README.md** - This documentation file

## How to Use
1. Make sure your NAD27.xlsx and NAD83.xlsx files are in the same folder as these scripts
2. Double-click on **merge_monuments.bat** to run the merger
3. The script will create a new Excel file named `Merged_Monuments_YYYYMMDD_HHMMSS.xlsx`

## Data Structure

### NAD27 Epochs
- **Provisional**: DATE = 00/00/00 (columns prefixed with NAD27_PROV_)
- **Adjusted 1**: First real date (columns prefixed with NAD27_ADJ1_)
- **Adjusted 2**: Second real date if exists (columns prefixed with NAD27_ADJ2_)

### NAD83 Epochs
- **Original**: EPOCH = 1 (columns prefixed with NAD83_ORIG_)
- **Adjusted 1**: EPOCH = 2 (columns prefixed with NAD83_ADJ1_)
- **Adjusted 2**: EPOCH = 3 if exists (columns prefixed with NAD83_ADJ2_)

## Output File Structure
Each monument has a single row with:
- Core fields: NAME, MAPNF, MAPNTS, ZONE, COMMUNITY, Old_Name
- NAD27 data: Up to 3 sets of coordinates (Provisional, Adjusted 1, Adjusted 2)
- NAD83 data: Up to 3 sets of coordinates (Original, Adjusted 1, Adjusted 2)

## Statistics Provided
The script will display:
- Total monuments processed
- Monuments with NAD27 data
- Monuments with NAD83 data
- Monuments in both systems
- Breakdown of provisional/adjusted counts

## Requirements
- Python 3.x
- pandas library
- openpyxl library

The batch file will automatically install these libraries if they're not present.

## Troubleshooting
If you encounter errors:
1. Make sure NAD27.xlsx and NAD83.xlsx are in the same folder
2. Ensure Python is installed and in your PATH
3. Check that the Excel files are not open in another program
4. Review the error messages displayed in the console

## Output
The merged file will be created with a timestamp in the filename to prevent overwriting previous merges.
