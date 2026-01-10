from crewai_tools import tool
import requests

@tool("Bus Search Tool")
def bus_search_tool(
    departure: str,
    destination: str,
    date: str,
    seat_type: str = None,
    max_price: int = None
) -> str:
    """
    Searches for available bus options between cities.
    
    Args:
        departure: Departure city name
        destination: Destination city name
        date: Travel date in YYYY-MM-DD format
        seat_type: Optional seat type filter (Sleeper, Sitting, AC, Non-AC)
        max_price: Optional maximum price per ticket
    
    Returns:
        JSON string with available bus options
    """
    
    # Example: Call to real bus booking API
    # api_url = "https://api.busbooking.com/search"
    # params = {
    #     "from": departure,
    #     "to": destination,
    #     "date": date,
    #     "seat_type": seat_type,
    #     "max_price": max_price
    # }
    # response = requests.get(api_url, params=params)
    # return response.json()
    
    # For now, return simulated data
    simulated_results = {
        "results": [
            {
                "operator": "RedBus Travels",
                "departure_time": "20:00",
                "arrival_time": "04:00",
                "seat_type": "AC Sleeper",
                "price": 850,
                "seats_available": 12
            },
            {
                "operator": "VRL Travels",
                "departure_time": "21:30",
                "arrival_time": "05:30",
                "seat_type": "AC Sleeper",
                "price": 920,
                "seats_available": 8
            },
            {
                "operator": "SRS Travels",
                "departure_time": "19:00",
                "arrival_time": "03:00",
                "seat_type": "Non-AC Sleeper",
                "price": 650,
                "seats_available": 15
            }
        ]
    }
    
    return str(simulated_results)


@tool("Validate Route Tool")
def validate_route_tool(departure: str, destination: str) -> str:
    """
    Validates if a bus route exists between two cities.
    
    Args:
        departure: Departure city
        destination: Destination city
    
    Returns:
        Validation result with route feasibility
    """
    
    # Common invalid routes
    invalid_routes = [
        ("Delhi", "New York"),
        ("Mumbai", "London"),
        # Add more as needed
    ]
    
    if (departure, destination) in invalid_routes:
        return f"Route from {departure} to {destination} is not feasible by bus."
    
    return f"Route from {departure} to {destination} is valid."