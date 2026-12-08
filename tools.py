# tools.py

from crewai.tools import tool
import requests


@tool("Bus Search Tool")
def bus_search_tool(
    departure: str,
    destination: str,
    date: str,
    seat_type: str = None,
    max_price: int = None,
) -> str:
    """
    Searches for available bus options between cities (simulation wrapper).

    Args:
        departure: Departure city name
        destination: Destination city name
        date: Travel date in YYYY-MM-DD or natural language format
        seat_type: Optional seat type filter (Sleeper, Sitting, AC, Non-AC)
        max_price: Optional maximum price per ticket

    Returns:
        JSON-like string with available bus options (simulated for now)
    """

    # Example real API call (commented out for now):
    # api_url = "https://api.busbooking.com/search"
    # params = {
    #     "from": departure,
    #     "to": destination,
    #     "date": date,
    #     "seat_type": seat_type,
    #     "max_price": max_price,
    # }
    # response = requests.get(api_url, params=params)
    # return response.text

    # Simulated data for now
    simulated_results = {
        "query": {
            "from": departure,
            "to": destination,
            "date": date,
            "seat_type": seat_type,
            "max_price": max_price,
        },
        "results": [
            {
                "operator": "RedBus Travels",
                "departure_time": "20:00",
                "arrival_time": "04:00",
                "seat_type": "AC Sleeper",
                "price": 850,
                "seats_available": 12,
                "boarding_point": "Main Bus Stand",
            },
            {
                "operator": "VRL Travels",
                "departure_time": "21:30",
                "arrival_time": "05:30",
                "seat_type": "AC Sleeper",
                "price": 920,
                "seats_available": 8,
                "boarding_point": "City Center Pickup Point",
            },
            {
                "operator": "SRS Travels",
                "departure_time": "19:00",
                "arrival_time": "03:00",
                "seat_type": "Non-AC Sleeper",
                "price": 650,
                "seats_available": 15,
                "boarding_point": "Old Bus Depot",
            },
        ],
        "note": "These results are simulated for demonstration only.",
    }

    return str(simulated_results)


@tool("Validate Route Tool")
def validate_route_tool(departure: str, destination: str) -> str:
    """
    Validates if a bus route is feasible between two cities.

    Args:
        departure: Departure city
        destination: Destination city

    Returns:
        Text result with route feasibility information
    """

    invalid_routes = [
        ("Delhi", "New York"),
        ("Mumbai", "London"),
        # Add more as needed
    ]

    if (departure, destination) in invalid_routes:
        return (
            f"Route from {departure} to {destination} is NOT feasible by bus. "
            "Suggest using flights instead."
        )

    return (
        f"Route from {departure} to {destination} is generally feasible by bus "
        "within India or nearby regions (simulation check only)."
    )
