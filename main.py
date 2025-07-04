from fastapi import FastAPI, HTTPException
from models import LocationsRequest
from geo_lookup import get_info

app = FastAPI(title="PIN Code and Building Lookup API")

@app.post("/get_info/")
def get_info_batch(request: LocationsRequest):
    response = []

    for loc in request.locations:
        try:
            lat_str, lon_str = loc.location.split(",")
            lat = float(lat_str.strip())
            lon = float(lon_str.strip())
        except ValueError:
            raise HTTPException(status_code=400, detail=f"Invalid location format: {loc.location}")

        info = get_info(lat, lon, request.mode)
        result = {
            "location": loc.location,
            "postalCode": info.get("pincode"),
            "building": info.get("building_osm_id"),
            "confidence": info.get("confidence"),
        }
        response.append(result)

    return response

