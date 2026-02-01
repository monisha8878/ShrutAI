# tools.py
from langchain.tools import tool
from .database import stations_collection

@tool
def find_nearest_station(location: str) -> str:
    """
    Finds the nearest Battery Smart swap station based on user's location.
    Use this when the user asks about nearby stations.
    """

    station = stations_collection.find_one(
        {"area": {"$regex": location, "$options": "i"}}
    )

    if not station:
        return "Abhi aapke paas koi nearby station available nahi hai."

    return (
        f"{station['name']} station {station.get('distance_km', '1–2')} km door hai "
        f"aur wahan {station.get('available_batteries', 'kuch')} batteries available hain."
    )
