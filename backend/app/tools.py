from langchain.tools import tool

@tool
def find_nearest_station(location: str) -> str:
    """
    Finds the nearest Battery Smart swap station based on user's location.
    Use this when the user asks about nearby stations.
    """
    stations = {
        "indiranagar": "Station A is 1.2 km away with 15 batteries.",
        "koramangala": "Station B is 0.5 km away with 8 batteries.",
        "huda city center": "Station C is 2 km away with 20 batteries."
    }

    return stations.get(
        location.lower(),
        f"I found a station near {location}, about 3 km away."
    )
