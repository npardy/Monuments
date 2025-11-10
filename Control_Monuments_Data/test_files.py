"""
Test script to verify NAD27 and NAD83 files can be read
and preview the merge structure
"""

import pandas as pd
from pathlib import Path
import sys

BASE_PATH = Path(__file__).parent
NAD27_FILE = BASE_PATH / "NAD27.xlsx"
NAD83_FILE = BASE_PATH / "NAD83.xlsx"

def test_files():
    print("=" * 60)
    print("Monument Data Merger - File Test")
    print("=" * 60)
    
    # Test NAD27
    print(f"\nTesting NAD27 file: {NAD27_FILE.name}")
    if not NAD27_FILE.exists():
        print("  ERROR: File not found!")
        return False
    
    try:
        nad27_df = pd.read_excel(NAD27_FILE)
        print(f"  ✓ File readable")
        print(f"  ✓ Rows: {len(nad27_df)}")
        print(f"  ✓ Columns: {len(nad27_df.columns)}")
        print(f"  ✓ Column names: {', '.join(nad27_df.columns[:10])}...")
        
        # Check for required columns
        required = ['NAME', 'LAT', 'LONG', 'DATE', 'EPOCH']
        missing = [col for col in required if col not in nad27_df.columns]
        if missing:
            print(f"  WARNING: Missing columns: {', '.join(missing)}")
        else:
            print(f"  ✓ All required columns present")
        
        # Show sample monument with multiple epochs
        sample_monuments = nad27_df.groupby('NAME').size()
        multi_epoch = sample_monuments[sample_monuments > 1]
        if not multi_epoch.empty:
            sample_name = multi_epoch.index[0]
            sample_data = nad27_df[nad27_df['NAME'] == sample_name]
            print(f"\n  Sample monument with multiple epochs: {sample_name}")
            for idx, row in sample_data.iterrows():
                print(f"    Epoch {row.get('EPOCH', 'N/A')}: DATE={row.get('DATE', 'N/A')}, COND={row.get('COND', 'N/A')}")
        
    except Exception as e:
        print(f"  ERROR: {e}")
        return False
    
    # Test NAD83
    print(f"\nTesting NAD83 file: {NAD83_FILE.name}")
    if not NAD83_FILE.exists():
        print("  ERROR: File not found!")
        return False
    
    try:
        nad83_df = pd.read_excel(NAD83_FILE)
        print(f"  ✓ File readable")
        print(f"  ✓ Rows: {len(nad83_df)}")
        print(f"  ✓ Columns: {len(nad83_df.columns)}")
        print(f"  ✓ Column names: {', '.join(nad83_df.columns[:10])}...")
        
        # Check for required columns
        required = ['NAME', 'LAT', 'LONG', 'EPOCH', 'ADJ_DATE']
        missing = [col for col in required if col not in nad83_df.columns]
        if missing:
            print(f"  WARNING: Missing columns: {', '.join(missing)}")
        else:
            print(f"  ✓ All required columns present")
        
        # Show sample monument with multiple epochs
        sample_monuments = nad83_df.groupby('NAME').size()
        multi_epoch = sample_monuments[sample_monuments > 1]
        if not multi_epoch.empty:
            sample_name = multi_epoch.index[0]
            sample_data = nad83_df[nad83_df['NAME'] == sample_name]
            print(f"\n  Sample monument with multiple epochs: {sample_name}")
            for idx, row in sample_data.iterrows():
                print(f"    Epoch {row.get('EPOCH', 'N/A')}: ADJ_DATE={row.get('ADJ_DATE', 'N/A')}, MONCOND={row.get('MONCOND', 'N/A')}")
        
    except Exception as e:
        print(f"  ERROR: {e}")
        return False
    
    # Find common monuments
    print("\n" + "=" * 60)
    print("Common Monuments Analysis")
    print("=" * 60)
    
    nad27_names = set(nad27_df['NAME'].unique())
    nad83_names = set(nad83_df['NAME'].unique())
    
    common = nad27_names & nad83_names
    only_nad27 = nad27_names - nad83_names
    only_nad83 = nad83_names - nad27_names
    
    print(f"  Monuments in both files: {len(common)}")
    print(f"  Only in NAD27: {len(only_nad27)}")
    print(f"  Only in NAD83: {len(only_nad83)}")
    
    if common:
        print(f"\n  First 5 common monuments: {list(sorted(common))[:5]}")
    
    print("\n" + "=" * 60)
    print("✓ Files are ready for merging!")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    success = test_files()
    input("\nPress Enter to exit...")
    sys.exit(0 if success else 1)
