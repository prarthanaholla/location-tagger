from shapely.geometry import Point
import geopandas as gpd
from geopy.distance import geodesic

# Load data once at startup
polygons_gdf = gpd.read_file("data/pincode_boundaries.geojson").to_crs("EPSG:4326")
points_gdf = gpd.read_file("data/addr_points.geojson").to_crs("EPSG:4326")
buildings_gdf = gpd.read_file("data/jayanagar_buildings.geojson").to_crs("EPSG:4326")

# Create spatial indexes
polygons_sindex = polygons_gdf.sindex
buildings_sindex = buildings_gdf.sindex

def get_pincode_from_location(lat: float, lon: float) -> (str, str):
    point = Point(lon, lat)
    possible_matches_idx = list(polygons_sindex.intersection(point.bounds))
    possible_matches = polygons_gdf.iloc[possible_matches_idx]
    match = possible_matches[possible_matches.geometry.contains(point)]

    if not match.empty:
        code = match.iloc[0].get("addr:postcode") or match.iloc[0].get("postal_code")
        return code, "polygon"

    # Fallback to nearest addr:postcode point
    if not points_gdf.empty:
        points_gdf["distance"] = points_gdf.geometry.apply(
            lambda p: geodesic((lat, lon), (p.y, p.x)).meters
        )
        nearest = points_gdf.sort_values("distance").iloc[0]
        return nearest.get("addr:postcode"), "nearest_point"

    return None, "not_found"

def get_building_from_location(lat: float, lon: float, buffer_radius=0.00002) -> (str, str):
    point = Point(lon, lat)
    buffered_point = point.buffer(buffer_radius)

    possible_matches_idx = list(buildings_sindex.intersection(buffered_point.bounds))
    possible_matches = buildings_gdf.iloc[possible_matches_idx]
    bmatch = possible_matches[possible_matches.geometry.intersects(buffered_point)]

    if not bmatch.empty:
        b = bmatch.iloc[0]
        return b.get("osm_way_id") or b.get("osm_id"), "intersected"

    return None, "not_found"

def get_info(lat: float, lon: float, mode: int = 3) -> dict:
    result = {"lat": lat, "lon": lon}
    
    if mode in (1, 3):
        pincode, confidence = get_pincode_from_location(lat, lon)
        result["pincode"] = pincode
        result["confidence"] = confidence

    if mode in (2, 3):
        building_id, _ = get_building_from_location(lat, lon)
        result["building_osm_id"] = building_id

    return result

