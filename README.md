# Control Monuments Interactive Map Viewer

An interactive web-based map viewer for viewing and exporting control monument data from Newfoundland and Labrador.

## Features

- **Interactive Map**: View all 7,656+ control monuments on an interactive Leaflet map
- **Search Functionality**: Search monuments by name, community, or place
- **Detailed Information**: Click on any monument to view comprehensive data including:
  - NAD83 coordinates (all epochs)
  - NAD27 coordinates (provisional and adjusted)
  - Vertical control data
  - Monument descriptions and metadata
- **Multi-Select & Export**: Select multiple monuments and export them to PNEZD CSV format
- **Marker Clustering**: Automatic clustering for better performance with large datasets

## Quick Start

### 1. Generate the Map Data CSV

First, convert the monument text files to CSV format:

```bash
python3 create_monument_csv.py
```

This will create `monuments_map_data.csv` with all monument data.

### 2. Open the Map

Simply open `monument_map.html` in your web browser:

```bash
# On Linux
xdg-open monument_map.html

# On macOS
open monument_map.html

# On Windows
start monument_map.html
```

Or use a local web server (recommended):

```bash
# Using Python
python3 -m http.server 8000

# Then open http://localhost:8000/monument_map.html in your browser
```

## How to Use

### Viewing Monument Details

1. Click on any monument marker on the map
2. A popup will show basic information
3. Click "View Full Details" to see comprehensive data in the sidebar
4. The sidebar shows collapsible sections for:
   - Basic information (name, coordinates, community)
   - Monument description
   - NAD83 data (all epochs)
   - NAD27 data (provisional and adjusted)
   - Vertical control data

### Searching for Monuments

1. Use the search bar in the top-left corner
2. Type a monument name (e.g., "019004"), community (e.g., "CAPPAHAYDEN"), or place
3. Click on a search result to zoom to that monument

### Selecting and Exporting Monuments

1. **Enable Selection Mode**: Click "Enable Selection Mode" button
2. **Select Monuments**:
   - Click on monument markers to select them
   - OR check the "Select for export" checkbox in the popup
3. **Export**: Click "Export Selected to PNEZD CSV"

The exported CSV will contain columns:
- **Point**: Monument name with datum/epoch suffix (e.g., "019004-NAD83", "019004-NAD27_Prov_Epoch1")
- **Northing**: UTM Northing coordinate
- **Easting**: UTM Easting coordinate
- **Elevation**: Elevation in meters
- **Description**: Datum, condition, and monument type

### PNEZD Export Format

Each selected monument generates multiple rows in the export:

- **NAD83 rows**: One row per epoch
  - Format: `MONUMENTNAME-NAD83_Epoch#`
  - Single epoch monuments: `MONUMENTNAME-NAD83`

- **NAD27 rows**: Separate rows for provisional and adjusted data
  - Provisional: `MONUMENTNAME-NAD27_Prov_Epoch#`
  - Adjusted: `MONUMENTNAME-NAD27_Adj_Epoch#`

- **Vertical rows**: One row for vertical control data
  - Format: `MONUMENTNAME-VERTICAL`

## Data Structure

### Input Files

The application reads from the following text files in `Control_Monuments_Data/`:

- **NAD83.TXT**: NAD83 coordinate data with multiple epochs
- **NAD27.TXT**: NAD27 coordinate data (provisional and adjusted)
- **Vertical.TXT**: Vertical control data
- **Desc_Control.TXT**: Monument descriptions
- **Desc_BM.TXT**: Benchmark descriptions

### CSV Format

The generated `monuments_map_data.csv` contains:

```
NAME,COMMUNITY,PLACE,ZONE,LAT_DD,LON_DD,DESCRIPTION,NAD83_JSON,NAD27_JSON,VERTICAL_JSON
```

- Coordinates in decimal degrees
- Detailed data stored as JSON strings for efficient loading

## Technical Details

### Technologies Used

- **Leaflet.js**: Open-source mapping library
- **Leaflet.markercluster**: Marker clustering for performance
- **PapaParse**: CSV parsing library
- **OpenStreetMap**: Base map tiles

### Browser Compatibility

- Chrome/Edge (recommended)
- Firefox
- Safari
- Modern mobile browsers

### Performance

- Handles 7,600+ monuments efficiently
- Marker clustering reduces visual clutter
- Lazy loading of detailed data in sidebar

## Troubleshooting

### Map doesn't load

- Make sure `monuments_map_data.csv` exists in the same directory as `monument_map.html`
- Check browser console for errors (F12)
- Try using a local web server instead of opening file directly

### Search not working

- Type at least 2 characters
- Search is case-insensitive
- Limited to 20 results for performance

### Export fails

- Ensure at least one monument is selected
- Check browser's download settings
- Make sure popup blockers aren't interfering

## Files

```
Monuments/
├── monument_map.html           # Main HTML map viewer
├── create_monument_csv.py      # CSV conversion script
├── monuments_map_data.csv      # Generated map data
├── README.md                    # This file
└── Control_Monuments_Data/     # Source data files
    ├── NAD83.TXT
    ├── NAD27.TXT
    ├── Vertical.TXT
    ├── Desc_Control.TXT
    └── Desc_BM.TXT
```

## Future Enhancements

- [ ] Add ArcGIS data integration
- [ ] Filter monuments by datum, condition, or community
- [ ] Print/PDF export of monument details
- [ ] Mobile-optimized layout
- [ ] Offline mode support

## License

Data provided by Geodetic Survey Division and other surveying agencies.

## Support

For issues or questions, please refer to the monument data documentation or contact the appropriate surveying authority.
