#!/usr/bin/env python3
"""
Fetch Hanoi GIS data from official sources.
Sources:
- https://data.vqh.hanoi.gov.vn/ - Hanoi Planning and Architecture Portal
- https://iquyhoach.com/ - iQuyHoach portal
"""

import os
import json
import requests
from pathlib import Path
from datetime import datetime

DATA_DIR = Path(__file__).parent.parent / "data" / "hanoi"
METADATA_DIR = Path(__file__).parent.parent / "metadata"

DATA_DIR.mkdir(parents=True, exist_ok=True)
METADATA_DIR.mkdir(parents=True, exist_ok=True)

# Hanoi data sources
SOURCES = {
    "vqh_portal": {
        "name": "Hanoi Planning and Architecture Portal",
        "url": "https://data.vqh.hanoi.gov.vn/",
        "api_base": "https://data.vqh.hanoi.gov.vn/api"
    },
    "iquyhoach": {
        "name": "iQuyHoach Portal",
        "url": "https://iquyhoach.com/",
        "api_base": None
    }
}

def explore_vqh_portal():
    """Explore the Hanoi VQH data portal."""
    print("\nExploring Hanoi VQH Portal...")
    print(f"  URL: {SOURCES['vqh_portal']['url']}")
    
    try:
        # Try to access the main page
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(
            SOURCES['vqh_portal']['url'],
            headers=headers,
            timeout=30
        )
        
        print(f"  Status: HTTP {response.status_code}")
        
        if response.status_code == 200:
            # Try to find API endpoints or data links
            content = response.text
            
            # Look for dataset links
            import re
            # Find potential GeoJSON/Shapefile links
            data_links = re.findall(r'href="([^"]+\.(?:geojson|json|shp|zip))"', content, re.IGNORECASE)
            print(f"  Found {len(data_links)} potential data links")
            
            return {
                "accessible": True,
                "status_code": response.status_code,
                "potential_links": data_links[:10]
            }
        else:
            return {
                "accessible": False,
                "status_code": response.status_code,
                "error": f"HTTP {response.status_code}"
            }
            
    except Exception as e:
        print(f"  Error: {e}")
        return {
            "accessible": False,
            "error": str(e)
        }

def explore_iquyhoach():
    """Explore the iQuyHoach portal."""
    print("\nExploring iQuyHoach Portal...")
    print(f"  URL: {SOURCES['iquyhoach']['url']}")
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(
            SOURCES['iquyhoach']['url'],
            headers=headers,
            timeout=30
        )
        
        print(f"  Status: HTTP {response.status_code}")
        
        if response.status_code == 200:
            return {
                "accessible": True,
                "status_code": response.status_code,
                "content_preview": response.text[:500]
            }
        else:
            return {
                "accessible": False,
                "status_code": response.status_code
            }
            
    except Exception as e:
        print(f"  Error: {e}")
        return {
            "accessible": False,
            "error": str(e)
        }

def fetch_gadm_hanoi():
    """
    Fetch Hanoi boundaries from GADM (as fallback).
    GADM level 2 = districts, level 3 = wards
    """
    print("\nFetching Hanoi boundaries from GADM...")
    
    # Filter GADM data for Hanoi only
    try:
        # Download full Vietnam districts
        url = "https://geodata.ucdavis.edu/gadm/gadm4.1/json/gadm41_VNM_2.json"
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=60)
        
        if response.status_code == 200:
            data = response.json()
            
            # Filter for Hanoi (NAME_1 = "Hà Nội")
            hanoi_features = [
                f for f in data.get('features', [])
                if f.get('properties', {}).get('NAME_1') == "Hà Nội"
            ]
            
            hanoi_data = {
                "type": "FeatureCollection",
                "features": hanoi_features,
                "crs": data.get('crs')
            }
            
            output_path = DATA_DIR / "hanoi_districts_gadm.geojson"
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(hanoi_data, f, ensure_ascii=False, indent=2)
            
            print(f"  ✓ Saved {len(hanoi_features)} Hanoi districts to {output_path.name}")
            return True
        else:
            print(f"  ✗ HTTP {response.status_code}")
            return False
            
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False

def main():
    print("="*60)
    print("Hanoi GIS Data Fetcher")
    print("="*60)
    
    results = {
        "vqh_portal": None,
        "iquyhoach": None,
        "gadm": False,
        "timestamp": datetime.now().isoformat()
    }
    
    # 1. Explore VQH portal
    results["vqh_portal"] = explore_vqh_portal()
    
    # 2. Explore iQuyHoach
    results["iquyhoach"] = explore_iquyhoach()
    
    # 3. Try GADM as fallback
    results["gadm"] = fetch_gadm_hanoi()
    
    # 4. Save metadata
    metadata = {
        "city": "Hanoi",
        "sources_explored": {
            "vqh_portal": {
                "accessible": results["vqh_portal"].get("accessible", False),
                "url": SOURCES['vqh_portal']['url'],
                "notes": "Official Hanoi Planning Portal"
            },
            "iquyhoach": {
                "accessible": results["iquyhoach"].get("accessible", False),
                "url": SOURCES['iquyhoach']['url'],
                "notes": "iQuyHoach planning data portal"
            }
        },
        "fallback_source": {
            "name": "GADM",
            "url": "https://gadm.org",
            "data_fetched": results["gadm"]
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
    print(f"VQH Portal accessible: {results['vqh_portal'].get('accessible', False)}")
    print(f"iQuyHoach accessible: {results['iquyhoach'].get('accessible', False)}")
    print(f"GADM fallback: {'✓' if results['gadm'] else '✗'}")
    print(f"Metadata saved to: {metadata_file}")
    
    return results

if __name__ == "__main__":
    main()
