"""
Monument Data Merger - NAD27 and NAD83
Merges multiple epoch data from NAD27 and NAD83 Excel files into a single row per monument
"""

import pandas as pd
import numpy as np
from pathlib import Path
import sys
import os
from datetime import datetime

# Configuration
BASE_PATH = Path(__file__).parent
NAD27_FILE = BASE_PATH / "NAD27.xlsx"
NAD83_FILE = BASE_PATH / "NAD83.xlsx"
OUTPUT_FILE = BASE_PATH / f"Merged_Monuments_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"

def parse_nad27_data(df):
    """
    Parse NAD27 data and organize by monument name.
    Separates Provisional (DATE = 00/00/00) from Adjusted entries.
    """
    monument_data = {}
    
    for _, row in df.iterrows():
        name = str(row['NAME'])
        
        if name not in monument_data:
            monument_data[name] = {
                'provisional': None,
                'adjusted': []
            }
        
        # Check if it's provisional (DATE = 00/00/00 or empty)
        date_val = str(row.get('DATE', ''))
        if date_val in ['00/00/00', '0', 'nan', '']:
            monument_data[name]['provisional'] = row
        else:
            monument_data[name]['adjusted'].append(row)
    
    # Sort adjusted entries by date
    for name in monument_data:
        if monument_data[name]['adjusted']:
            monument_data[name]['adjusted'].sort(key=lambda x: x.get('DATE', ''))
    
    return monument_data

def parse_nad83_data(df):
    """
    Parse NAD83 data and organize by monument name.
    Epoch 1 is Original, Epoch 2+ are Adjusted
    """
    monument_data = {}
    
    for _, row in df.iterrows():
        name = str(row['NAME'])
        
        if name not in monument_data:
            monument_data[name] = {
                'original': None,
                'adjusted': []
            }
        
        epoch = row.get('EPOCH', 1)
        
        if epoch == 1:
            monument_data[name]['original'] = row
        else:
            monument_data[name]['adjusted'].append(row)
    
    # Sort adjusted entries by epoch
    for name in monument_data:
        if monument_data[name]['adjusted']:
            monument_data[name]['adjusted'].sort(key=lambda x: x.get('EPOCH', 999))
    
    return monument_data

def create_merged_row(name, nad27_data, nad83_data):
    """
    Create a single merged row for a monument
    """
    merged = {'NAME': name}
    
    # Get data for this monument
    nad27 = nad27_data.get(name, {'provisional': None, 'adjusted': []})
    nad83 = nad83_data.get(name, {'original': None, 'adjusted': []})
    
    # Core fields - try to get from either dataset
    core_fields = ['MAPNF', 'MAPNTS', 'ZONE', 'COMMUNITY']
    for field in core_fields:
        value = None
        # Try NAD83 first
        if nad83['original'] is not None:
            value = nad83['original'].get(field)
        # Then NAD27
        if value is None or pd.isna(value):
            if nad27['provisional'] is not None:
                value = nad27['provisional'].get(field)
            elif nad27['adjusted']:
                value = nad27['adjusted'][0].get(field)
        merged[field] = value
    
    # Add Old_Name from NAD83 if exists
    if nad83['original'] is not None:
        merged['Old_Name'] = nad83['original'].get('Old_Name')
    
    # NAD27 Provisional fields
    nad27_fields = ['LAT', 'LONG', 'EAST', 'NORTH', 'ELEV', 'DATE', 'COND', 
                    'SCALE', 'CONVERG', 'INTER']
    
    if nad27['provisional'] is not None:
        for field in nad27_fields:
            merged[f'NAD27_PROV_{field}'] = nad27['provisional'].get(field)
    else:
        for field in nad27_fields:
            merged[f'NAD27_PROV_{field}'] = None
    
    # NAD27 Adjusted fields (up to 2)
    for adj_num in range(2):
        if adj_num < len(nad27['adjusted']):
            for field in nad27_fields:
                merged[f'NAD27_ADJ{adj_num+1}_{field}'] = nad27['adjusted'][adj_num].get(field)
        else:
            for field in nad27_fields:
                merged[f'NAD27_ADJ{adj_num+1}_{field}'] = None
    
    # NAD83 fields
    nad83_fields = ['LAT', 'LONG', 'EAST', 'NORTH', 'ELEV', 'ADJ_DATE', 'MONCOND',
                    'MONTYPE', 'GEOID_UND', 'GEOID_MOD', 'SCALE', 'CONVERG',
                    'VISIBLE', 'COMMENT', 'VICINITY', 'INSTALL', 'INSPECT',
                    'ELEVTYPE', 'EAGENCY', 'VDATUM', 'VERTICAL']
    
    # NAD83 Original
    if nad83['original'] is not None:
        for field in nad83_fields:
            merged[f'NAD83_ORIG_{field}'] = nad83['original'].get(field)
    else:
        for field in nad83_fields:
            merged[f'NAD83_ORIG_{field}'] = None
    
    # NAD83 Adjusted (up to 2)
    for adj_num in range(2):
        if adj_num < len(nad83['adjusted']):
            for field in nad83_fields:
                merged[f'NAD83_ADJ{adj_num+1}_{field}'] = nad83['adjusted'][adj_num].get(field)
        else:
            for field in nad83_fields:
                merged[f'NAD83_ADJ{adj_num+1}_{field}'] = None
    
    return merged

def main():
    """
    Main execution function
    """
    print("=" * 60)
    print("Monument Data Merger - NAD27 and NAD83")
    print("=" * 60)
    
    # Check if input files exist
    if not NAD27_FILE.exists():
        print(f"ERROR: NAD27 file not found: {NAD27_FILE}")
        input("Press Enter to exit...")
        sys.exit(1)
    
    if not NAD83_FILE.exists():
        print(f"ERROR: NAD83 file not found: {NAD83_FILE}")
        input("Press Enter to exit...")
        sys.exit(1)
    
    print(f"\nReading NAD27 file: {NAD27_FILE.name}")
    try:
        nad27_df = pd.read_excel(NAD27_FILE)
        print(f"  - Found {len(nad27_df)} rows")
    except Exception as e:
        print(f"ERROR reading NAD27 file: {e}")
        input("Press Enter to exit...")
        sys.exit(1)
    
    print(f"\nReading NAD83 file: {NAD83_FILE.name}")
    try:
        nad83_df = pd.read_excel(NAD83_FILE)
        print(f"  - Found {len(nad83_df)} rows")
    except Exception as e:
        print(f"ERROR reading NAD83 file: {e}")
        input("Press Enter to exit...")
        sys.exit(1)
    
    # Parse data
    print("\nParsing NAD27 data...")
    nad27_data = parse_nad27_data(nad27_df)
    print(f"  - Found {len(nad27_data)} unique monuments")
    
    print("\nParsing NAD83 data...")
    nad83_data = parse_nad83_data(nad83_df)
    print(f"  - Found {len(nad83_data)} unique monuments")
    
    # Get all unique monument names
    all_monuments = set(nad27_data.keys()) | set(nad83_data.keys())
    print(f"\nTotal unique monuments across both files: {len(all_monuments)}")
    
    # Create merged data
    print("\nMerging data...")
    merged_rows = []
    
    for i, name in enumerate(sorted(all_monuments)):
        if i % 100 == 0:
            print(f"  Processing monument {i+1} of {len(all_monuments)}...")
        
        merged_row = create_merged_row(name, nad27_data, nad83_data)
        merged_rows.append(merged_row)
    
    # Create DataFrame
    print("\nCreating output DataFrame...")
    merged_df = pd.DataFrame(merged_rows)
    
    # Sort by NAME
    merged_df = merged_df.sort_values('NAME')
    
    # Statistics
    print("\nStatistics:")
    print(f"  - Total monuments: {len(merged_df)}")
    
    # Count monuments in each dataset
    has_nad27 = merged_df['NAD27_PROV_LAT'].notna() | merged_df['NAD27_ADJ1_LAT'].notna()
    has_nad83 = merged_df['NAD83_ORIG_LAT'].notna()
    
    print(f"  - Monuments with NAD27 data: {has_nad27.sum()}")
    print(f"  - Monuments with NAD83 data: {has_nad83.sum()}")
    print(f"  - Monuments in both: {(has_nad27 & has_nad83).sum()}")
    print(f"  - Monuments only in NAD27: {(has_nad27 & ~has_nad83).sum()}")
    print(f"  - Monuments only in NAD83: {(~has_nad27 & has_nad83).sum()}")
    
    # Count provisional and adjusted
    has_prov = merged_df['NAD27_PROV_LAT'].notna()
    has_adj1 = merged_df['NAD27_ADJ1_LAT'].notna()
    has_adj2 = merged_df['NAD27_ADJ2_LAT'].notna()
    
    print(f"\n  NAD27 breakdown:")
    print(f"    - With provisional: {has_prov.sum()}")
    print(f"    - With adjusted 1: {has_adj1.sum()}")
    print(f"    - With adjusted 2: {has_adj2.sum()}")
    
    has_orig = merged_df['NAD83_ORIG_LAT'].notna()
    has_nad83_adj1 = merged_df['NAD83_ADJ1_LAT'].notna()
    has_nad83_adj2 = merged_df['NAD83_ADJ2_LAT'].notna()
    
    print(f"\n  NAD83 breakdown:")
    print(f"    - With original: {has_orig.sum()}")
    print(f"    - With adjusted 1: {has_nad83_adj1.sum()}")
    print(f"    - With adjusted 2: {has_nad83_adj2.sum()}")
    
    # Save to Excel
    print(f"\nSaving to: {OUTPUT_FILE.name}")
    try:
        with pd.ExcelWriter(OUTPUT_FILE, engine='openpyxl') as writer:
            merged_df.to_excel(writer, sheet_name='Merged_Monuments', index=False)
            
            # Adjust column widths
            worksheet = writer.sheets['Merged_Monuments']
            for column in worksheet.columns:
                max_length = 0
                column = [cell for cell in column]
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                worksheet.column_dimensions[column[0].column_letter].width = adjusted_width
        
        print("\n" + "=" * 60)
        print("SUCCESS! Merge completed successfully!")
        print(f"Output file: {OUTPUT_FILE}")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nERROR saving file: {e}")
        input("Press Enter to exit...")
        sys.exit(1)
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
