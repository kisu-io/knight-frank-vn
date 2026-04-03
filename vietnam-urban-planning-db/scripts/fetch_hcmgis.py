#!/usr/bin/env python3
"""
Fetch Ho Chi Minh City GIS data from HCMGIS and Open Data portals.
Sources:
- https://hcmgis.vn/ - HCMGIS platform
- https://opendata.hochiminhcity.gov.vn/ - HCMC Open Data Portal
"""

import os
import json
import requests
from pathlib import Path
from datetime import datetime

DATA_DIR = Path(__file__).parent.parent / "data" / "ho-chi-minh-city"
METADATA_DIR = Path(__file__).parent.parent / "metadata"

DATA_DIR.mkdir(parents=True, exist_ok=True)
METADATA_DIR.mkdir(parents=True, exist_ok=True)

# HCMGIS WMS/WFS endpoints
HCMGIS_SERVICES = {
    "base_url": "https://hcmgis.vn/",
    "wms": "https://hcmgis.vn/geoserver/wms",
    "wfs": "https://hcmgis.vn/geoserver/wfs"
}

# HCMC Open Data Portal
HCMC_OPENDATA_URL = "https://opendata.hochiminhcity.gov.vn/"

# Known layers from HCMGIS
KNOWN_LAYERS = [
    "hcm:province_boundary",      # Provincial boundary
    "hcm:district_boundary",        # District boundaries
    "hcm:ward_boundary",            # Ward boundaries
    "hcm:road_network",             # Road network
    "hcm:river_network",            # Rivers/canals
    "hcm:land_use",                 # Land use planning
    "hcm:planning_zones",           # Planning zones
]

def fetch_wfs_layer(layer_name, output_path):
    """Fetch a WFS layer from HCMGIS GeoServer."""
    params = {
        "service": "WFS",
        "version": "1.0.0",
        "request": "GetFeature",
        "typeName": layer_name,
        "outputFormat": "application/json",
        "srsName": "EPSG:4326"
    }
    
    try:
        print(f"  Fetching {layer_name}...")
        response = requests.get(
            HCMGIS_SERVICES["wfs"],
            params=params,
            timeout=120
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('features'):
                with open(output_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                print(f"  ✓ Saved: {output_path.name} ({len(data['features'])} features)")
                return True
            else:
                print(f"  ⚠ No features returned")
                return False
        else:
            print(f"  ✗ HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False

def fetch_opendata_catalog():
    """Explore HCMC Open Data Portal API."""
    print("\nExploring HCMC Open Data Portal...")
    print(f"  URL: {HCMC_OPENDATA_URL}")
    
    # CKAN API endpoints
    ckan_api = f"{HCMC_OPENDATA_URL}/api/3/action/"
    
    try:
        # Get package list
        response = requests.get(
            f"{ckan_api}package_list",
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                packages = data.get('result', [])
                print(f"  ✓ Found {len(packages)} datasets")
                return packages[:20]  # Return first 20
            else:
                print("  ✗ API returned error")
                return []
        else:
            print(f"  ✗ HTTP {response.status_code}")
            return []
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return []

def main():
    print("="*60)
    print("Ho Chi Minh City GIS Data Fetcher")
    print("="*60)
    
    results = {
        "hcmgis_layers": {},
        "opendata": [],
        "timestamp": datetime.now().isoformat()
    }
    
    # 1. Try to fetch from HCMGIS WFS
    print("\nFetching from HCMGIS WFS...")
    print("-" * 40)
    
    for layer in KNOWN_LAYERS:
        output_file = DATA_DIR / f"{layer.replace(':', '_')}.geojson"
        success = fetch_wfs_layer(layer, output_file)
        results["hcmgis_layers"][layer] = {
            "success": success,
            "file": str(output_file) if success else None
        }
    
    # 2. Try Open Data Portal
    print("\nFetching from HCMC Open Data Portal...")
    print("-" * 40)
    
    packages = fetch_opendata_catalog()
    results["opendata"] = packages
    
    # 3. Check if we have Thu Duc data from GISData repo
    thuduc_files = [
        "/home/saul-ai/.openclaw/workspace/vietnam-urban-planning-db/temp_gisdata/Thu Duc City Data - Thành phố Thủ Đức/ThuDucCity_boundary.json",
        "/home/saul-ai/.openclaw/workspace/vietnam-urban-planning-db/temp_gisdata/Thu Duc City Data - Thành phố Thủ Đức/ThuDucCity_ward.json"
    ]
    
    print("\nChecking for Thu Duc City data...")
    print("-" * 40)
    for src_file in thuduc_files:
        if os.path.exists(src_file):
            import shutil
            dest_name = Path(src_file).name.replace('.json', '.geojson')
            dest = DATA_DIR / dest_name
            shutil.copy(src_file, dest)
            print(f"  ✓ Copied: {dest_name}")
            results["thuduc"] = dest_name
    
    # 4. Save metadata
    metadata = {
        "city": "Ho Chi Minh City",
        "sources": {
            "hcmgis": {
                "url": HCMGIS_SERVICES["base_url"],
                "wfs": HCMGIS_SERVICES["wfs"],
                "layers_attempted": len(KNOWN_LAYERS),
                "layers_success": sum(1 for v in results["hcmgis_layers"].values() if v["success"])
            },
            "opendata": {
                "url": HCMC_OPENDATA_URL,
                "datasets_found": len(packages)
            }
        },
        "last_updated": datetime.now().isoformat(),
        "data_path": str(DATA_DIR)
    }
    
    metadata_file = DATA_DIR / "metadata.json"
    with open(metadata_file, 'w', encoding='utf-8') as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)
    
    # 5. Print summary
    print("\n" + "="*60)
    print("Summary")
    print("="*60)
    print(f"Data directory: {DATA_DIR}")
    print(f"HCMGIS layers: {metadata['sources']['hcmgis']['layers_success']}/{metadata['sources']['hcmgis']['layers_attempted']}")
    print(f"Open Data datasets found: {metadata['sources']['opendata']['datasets_found']}")
    print(f"Metadata saved to: {metadata_file}")
    
    return results

if __name__ == "__main__":
    main()
