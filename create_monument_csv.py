"""
Convert monument text files to CSV for web mapping
"""
import csv
import json
from pathlib import Path

BASE_PATH = Path(__file__).parent / "Control_Monuments_Data"
OUTPUT_FILE = Path(__file__).parent / "monuments_map_data.csv"

def parse_csv_line(line):
    """Parse a line with quoted CSV fields"""
    result = []
    in_quotes = False
    current = []

    for char in line:
        if char == '"':
            in_quotes = not in_quotes
        elif char == ',' and not in_quotes:
            result.append(''.join(current).strip())
            current = []
        else:
            current.append(char)

    if current:
        result.append(''.join(current).strip())

    return result

def parse_nad83_file():
    """Parse NAD83.TXT file"""
    file_path = BASE_PATH / "NAD83.TXT"
    monuments = {}

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()

    # Skip header
    for line in lines[1:]:
        if not line.strip():
            continue

        parts = parse_csv_line(line.strip())
        if len(parts) < 10:
            continue

        try:
            # Get fields
            name = parts[2].strip('"') if len(parts) > 2 else ''
            if not name or name == 'NAME':
                continue

            lat = parts[7].strip('"') if len(parts) > 7 else ''
            lon = parts[6].strip('"') if len(parts) > 6 else ''
            zone = parts[8].strip('"') if len(parts) > 8 else ''
            east = parts[9].strip('"') if len(parts) > 9 else ''
            north = parts[10].strip('"') if len(parts) > 10 else ''
            elev = parts[13].strip('"') if len(parts) > 13 else ''
            geoid = parts[14].strip('"') if len(parts) > 14 else ''
            community = parts[27].strip('"') if len(parts) > 27 else ''
            epoch = parts[29].strip('"') if len(parts) > 29 else '1'
            adj_date = parts[16].strip('"') if len(parts) > 16 else ''
            visible = parts[17].strip('"') if len(parts) > 17 else ''  # Interdivisible monuments
            moncond = parts[18].strip('"') if len(parts) > 18 else ''  # Condition
            montype = parts[19].strip('"') if len(parts) > 19 else ''  # Type

            # Initialize monument if not exists
            if name not in monuments:
                monuments[name] = {
                    'NAME': name,
                    'COMMUNITY': community,
                    'ZONE': zone,
                    'NAD83_data': []
                }

            # Add this epoch data
            monuments[name]['NAD83_data'].append({
                'epoch': epoch,
                'lat': lat,
                'lon': lon,
                'east': east,
                'north': north,
                'elev': elev,
                'geoid': geoid,
                'adj_date': adj_date,
                'visible': visible,
                'moncond': moncond,
                'montype': montype
            })

        except Exception as e:
            continue

    return monuments

def parse_nad27_file(monuments):
    """Parse NAD27.TXT file and add to monuments"""
    file_path = BASE_PATH / "NAD27.TXT"

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()

    for line in lines[1:]:
        if not line.strip():
            continue

        parts = parse_csv_line(line.strip())
        if len(parts) < 10:
            continue

        try:
            name = parts[0].strip('"')
            if not name or name == 'NAME':
                continue

            lat = parts[4].strip('"') if len(parts) > 4 else ''
            lon = parts[3].strip('"') if len(parts) > 3 else ''
            east = parts[6].strip('"') if len(parts) > 6 else ''
            north = parts[7].strip('"') if len(parts) > 7 else ''
            elev = parts[10].strip('"') if len(parts) > 10 else ''
            date = parts[11].strip('"') if len(parts) > 11 else ''
            cond = parts[12].strip('"') if len(parts) > 12 else ''
            epoch = parts[14].strip('"') if len(parts) > 14 else '1'

            # Initialize monument if not exists
            if name not in monuments:
                monuments[name] = {
                    'NAME': name,
                    'COMMUNITY': parts[15].strip('"') if len(parts) > 15 else '',
                    'ZONE': parts[8].strip('"') if len(parts) > 8 else '',
                    'NAD83_data': []
                }

            # Add NAD27 data
            if 'NAD27_data' not in monuments[name]:
                monuments[name]['NAD27_data'] = []

            monuments[name]['NAD27_data'].append({
                'epoch': epoch,
                'lat': lat,
                'lon': lon,
                'east': east,
                'north': north,
                'elev': elev,
                'date': date,
                'cond': cond
            })

        except Exception as e:
            continue

    return monuments

def parse_vertical_file(monuments):
    """Parse Vertical.TXT file and add to monuments"""
    file_path = BASE_PATH / "Vertical.TXT"

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()

    for line in lines[1:]:
        if not line.strip():
            continue

        parts = parse_csv_line(line.strip())
        if len(parts) < 10:
            continue

        try:
            name = parts[0].strip('"')
            if not name or name == 'NUMBER':
                continue

            agency = parts[2].strip('"') if len(parts) > 2 else ''
            lat = parts[3].strip('"') if len(parts) > 3 else ''
            lon = parts[4].strip('"') if len(parts) > 4 else ''
            elev = parts[10].strip('"') if len(parts) > 10 else ''
            order = parts[12].strip('"') if len(parts) > 12 else ''
            datum = parts[15].strip('"') if len(parts) > 15 else ''
            condition = parts[18].strip('"') if len(parts) > 18 else ''
            vicinity = parts[21].strip('"') if len(parts) > 21 else ''

            if name in monuments:
                monuments[name]['VERTICAL'] = {
                    'agency': agency,
                    'lat': lat,
                    'lon': lon,
                    'elev': elev,
                    'order': order,
                    'datum': datum,
                    'condition': condition,
                    'vicinity': vicinity
                }
        except Exception as e:
            continue

    return monuments

def parse_descriptions(monuments):
    """Parse description files"""
    # Parse Desc_Control.TXT
    file_path = BASE_PATH / "Desc_Control.TXT"

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()

    for line in lines[1:]:
        if not line.strip():
            continue

        parts = parse_csv_line(line.strip())
        if len(parts) < 6:
            continue

        try:
            name = parts[0].strip('"')
            if not name or name == 'NUMBER':
                continue

            place = parts[1].strip('"') if len(parts) > 1 else ''
            description = parts[5].strip('"') if len(parts) > 5 else ''

            if name in monuments:
                monuments[name]['PLACE'] = place
                monuments[name]['DESCRIPTION'] = description
        except Exception as e:
            continue

    return monuments

def decimal_degrees(dms_string):
    """Convert DMS to decimal degrees"""
    if not dms_string or dms_string.strip() == '':
        return None

    parts = dms_string.strip().split()
    if len(parts) >= 3:
        try:
            deg = float(parts[0])
            min = float(parts[1])
            sec = float(parts[2])
            return deg + min/60 + sec/3600
        except:
            return None
    return None

def write_csv(monuments):
    """Write monuments to CSV"""

    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)

        # Header
        writer.writerow([
            'NAME', 'COMMUNITY', 'PLACE', 'ZONE',
            'LAT_DD', 'LON_DD', 'DESCRIPTION',
            'NAD83_JSON', 'NAD27_JSON', 'VERTICAL_JSON'
        ])

        for name, data in monuments.items():
            # Get coordinates for mapping (prefer NAD83, fallback to NAD27, then Vertical)
            lat_dd = None
            lon_dd = None

            if data.get('NAD83_data'):
                nad83_latest = data['NAD83_data'][-1]
                lat_dd = decimal_degrees(nad83_latest.get('lat', ''))
                lon_dd = decimal_degrees(nad83_latest.get('lon', ''))

            if not lat_dd and data.get('NAD27_data'):
                nad27_latest = data['NAD27_data'][-1]
                lat_dd = decimal_degrees(nad27_latest.get('lat', ''))
                lon_dd = decimal_degrees(nad27_latest.get('lon', ''))

            if not lat_dd and data.get('VERTICAL'):
                lat_dd = decimal_degrees(data['VERTICAL'].get('lat', ''))
                lon_dd = decimal_degrees(data['VERTICAL'].get('lon', ''))

            # Skip if no coordinates
            if not lat_dd or not lon_dd:
                continue

            # Convert longitude to negative (west is negative)
            lon_dd = -abs(lon_dd)

            writer.writerow([
                name,
                data.get('COMMUNITY', ''),
                data.get('PLACE', ''),
                data.get('ZONE', ''),
                lat_dd,
                lon_dd,
                data.get('DESCRIPTION', ''),
                json.dumps(data.get('NAD83_data', [])),
                json.dumps(data.get('NAD27_data', [])),
                json.dumps(data.get('VERTICAL', {}))
            ])

    return len(monuments)

def main():
    print("Converting monument data to CSV for web mapping...")

    print("Parsing NAD83 data...")
    monuments = parse_nad83_file()
    print(f"  Found {len(monuments)} monuments")

    print("Parsing NAD27 data...")
    monuments = parse_nad27_file(monuments)
    print(f"  Total monuments: {len(monuments)}")

    print("Parsing Vertical data...")
    monuments = parse_vertical_file(monuments)

    print("Parsing descriptions...")
    monuments = parse_descriptions(monuments)

    print("Writing CSV...")
    count = write_csv(monuments)

    print(f"\nSuccess! Created {OUTPUT_FILE}")
    print(f"Total monuments with coordinates: {count}")

if __name__ == "__main__":
    main()
