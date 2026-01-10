from crewai import Crew, Process
from agents import bus_booking_agent, info_validator_agent, bus_search_agent
from tasks import create_booking_tasks

def book_bus_ticket(user_query):
    """
    Main function to run the bus booking crew
    
    Args:
        user_query: Initial user request (e.g., "I want to book a bus from Mumbai to Pune")
    
    Returns:
        Final booking summary
    """
    
    # Create tasks based on user query
    tasks = create_booking_tasks(user_query)
    
    # Create the crew
    crew = Crew(
        agents=[
            bus_booking_agent,
            info_validator_agent,
            bus_search_agent
        ],
        tasks=tasks,
        process=Process.sequential,  # Run tasks in order
        verbose=True,
        memory=True  # Enable conversation memory
    )
    
    # Run the crew
    result = crew.kickoff()
    
    return result


# Example usage
if __name__ == "__main__":
    # Simulated conversation
    user_request = "I want to book a bus from Mumbai to Pune for tomorrow evening"
    
    print("🚌 Bus Booking Assistant Started...")
    print("=" * 50)
    
    result = book_bus_ticket(user_request)
    
    print("\n" + "=" * 50)
    print("FINAL RESULT:")
    print(result)
