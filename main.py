# main.py

"""
Interactive Bus Booking Agent
==============================
An AI-powered conversational bus booking assistant using CrewAI.

Features:
- Step-by-step interactive booking
- Natural language paragraph input
- Intelligent recommendations
- Complete booking simulation

Author: [Your Name]
Date: January 2026
GitHub: https://github.com/YOUR_USERNAME/bus-booking-agent
"""

from crewai import Crew, Process
from dotenv import load_dotenv
from datetime import datetime
import os

from tasks import create_booking_tasks
from agents import bus_booking_agent, info_validator_agent, bus_search_agent

load_dotenv()


# ==========================================
# MAIN BOOKING PROCESSOR (shared by both modes)
# ==========================================

def process_booking(user_query: str):
    """
    Process booking using the multi-agent CrewAI workflow.

    Args:
        user_query (str): User's booking request or structured input

    Returns:
        str: Final booking summary / conversation transcript
    """

    try:
        tasks = create_booking_tasks(user_query)

        crew = Crew(
            agents=[bus_booking_agent, info_validator_agent, bus_search_agent],
            tasks=tasks,
            process=Process.sequential,
            verbose=True,
            memory=False,
        )

        print("\n🤖 AI agents are collaborating on your request...")
        print("⏳ This may take a few moments...\n")

        result = crew.kickoff()
        # `result` is usually a string-like response from the final task
        return result

    except Exception as e:
        print(f"\n❌ Error processing booking: {str(e)}")
        print("\n🔧 Troubleshooting:")
        print("1. Check your internet connection")
        print("2. Verify your OPENROUTER_API_KEY in .env file")
        print("3. Ensure you have enough API credits")
        print("4. Try with simpler input")
        print("\n💡 Tip: If the error persists, try again in a few moments.")
        return None


# ==========================================
# VERSION 1: STEP-BY-STEP INTERACTIVE
# ==========================================

def interactive_booking():
    """
    Step-by-step interactive booking where user inputs are collected,
    then passed as a structured query to the multi-agent crew.
    """

    print("\n" + "=" * 60)
    print("🚌 WELCOME TO BUS BOOKING ASSISTANT (Interactive Mode)")
    print("=" * 60)
    print("I'll help you book your bus ticket step by step.\n")

    booking_data = {}

    # Step 1: Departure City
    print("📍 Step 1/9: Route Information")
    while True:
        departure = input("   Where are you traveling FROM? ").strip()
        if departure and len(departure) >= 2:
            booking_data["departure"] = departure
            break
        else:
            print("   ⚠️  Please enter a valid departure city (at least 2 characters)")

    # Step 2: Destination City
    while True:
        destination = input("   Where are you traveling TO? ").strip()
        if (
            destination
            and len(destination) >= 2
            and destination.lower() != booking_data["departure"].lower()
        ):
            booking_data["destination"] = destination
            break
        elif not destination or len(destination) < 2:
            print("   ⚠️  Please enter a valid destination city (at least 2 characters)")
        else:
            print("   ⚠️  Destination must be different from departure city")

    # Step 3: Travel Date
    print("\n📅 Step 2/9: Travel Date")
    print("   Examples: 'tomorrow', 'Jan 15', '15/01/2026', 'next Monday'")
    while True:
        travel_date = input("   When would you like to travel? ").strip()
        if travel_date:
            booking_data["travel_date"] = travel_date
            break
        else:
            print("   ⚠️  Please enter a travel date")

    # Step 4: Departure Time
    print("\n🕐 Step 3/9: Departure Time")
    print("   Examples: 'morning', 'after 6 PM', '8:00 AM', 'evening', 'night'")
    while True:
        departure_time = input("   What time do you prefer? ").strip()
        if departure_time:
            booking_data["departure_time"] = departure_time
            break
        else:
            print("   ⚠️  Please enter a preferred time")

    # Step 5: Seat Type
    print("\n💺 Step 4/9: Seat Type")
    print("   1. AC Sleeper")
    print("   2. Non-AC Sleeper")
    print("   3. AC Seater/Sitting")
    print("   4. Non-AC Seater/Sitting")
    while True:
        seat_choice = input("   Enter choice (1-4): ").strip()
        seat_map = {
            "1": "AC Sleeper",
            "2": "Non-AC Sleeper",
            "3": "AC Seater",
            "4": "Non-AC Seater",
        }
        if seat_choice in seat_map:
            booking_data["seat_type"] = seat_map[seat_choice]
            break
        else:
            print("   ⚠️  Please enter a valid choice (1-4)")

    # Step 6: Budget
    print("\n💰 Step 5/9: Budget")
    print("   Examples: '500', '800-1000', 'under 600', 'around 750'")
    while True:
        budget = input("   What's your budget per ticket (₹)? ").strip()
        if budget:
            booking_data["budget"] = budget
            break
        else:
            print("   ⚠️  Please enter your budget")

    # Step 7: Number of Passengers
    print("\n👥 Step 6/9: Passengers")
    while True:
        passengers = input("   How many passengers? ").strip()
        if passengers.isdigit() and 0 < int(passengers) <= 10:
            booking_data["passengers"] = passengers
            break
        else:
            print("   ⚠️  Please enter a valid number (1-10)")

    # Step 8: Bus Operator Preference
    print("\n🚍 Step 7/9: Bus Operator")
    print("   Examples: 'VRL Travels', 'SRS Travels', 'RedBus Express'")
    operator = input("   Any preferred operator? (Press Enter for no preference): ").strip()
    booking_data["operator"] = operator if operator else "No preference"

    # Step 9: Trip Type
    print("\n🔄 Step 8/9: Trip Type")
    print("   1. One-way")
    print("   2. Round trip")
    while True:
        trip_type = input("   Enter choice (1-2): ").strip()
        if trip_type in ["1", "2"]:
            booking_data["trip_type"] = "One-way" if trip_type == "1" else "Round trip"
            break
        else:
            print("   ⚠️  Please enter 1 or 2")

    # Step 10: Return Date (if round trip)
    if booking_data["trip_type"] == "Round trip":
        print("\n📅 Return Date")
        while True:
            return_date = input("   When would you like to return? ").strip()
            if return_date:
                booking_data["return_date"] = return_date
                break
            else:
                print("   ⚠️  Please enter a return date")
    else:
        booking_data["return_date"] = "N/A"

    # Step 11: Contact Details
    print("\n📞 Step 9/9: Contact Information")
    while True:
        name = input("   Your name: ").strip()
        if name and len(name) >= 2:
            booking_data["name"] = name
            break
        else:
            print("   ⚠️  Please enter your name (at least 2 characters)")

    while True:
        contact = input("   Phone or Email: ").strip()
        if contact and len(contact) >= 10:
            booking_data["contact"] = contact
            break
        else:
            print("   ⚠️  Please enter valid contact (at least 10 characters)")

    print("\n" + "=" * 60)
    print("📋 PROCESSING YOUR BOOKING INFORMATION...")
    print("=" * 60)

    # Create natural-language query for crew
    user_query = f"""
    Book a bus ticket with the following details:

    - From: {booking_data['departure']}
    - To: {booking_data['destination']}
    - Date: {booking_data['travel_date']}
    - Time: {booking_data['departure_time']}
    - Seat Type: {booking_data['seat_type']}
    - Budget: ₹{booking_data['budget']} per ticket
    - Passengers: {booking_data['passengers']}
    - Operator: {booking_data['operator']}
    - Trip Type: {booking_data['trip_type']}
    - Return Date: {booking_data['return_date']}
    - Name: {booking_data['name']}
    - Contact: {booking_data['contact']}

    Please treat this as a SIMULATION. Suggest realistic options and a clear summary.
    """

    result = process_booking(user_query)
    return result


# ==========================================
# VERSION 2: PARAGRAPH INPUT
# ==========================================

def paragraph_booking():
    """
    User provides all details in one paragraph.
    This text is passed directly into the multi-agent workflow.
    """

    print("\n" + "=" * 60)
    print("🚌 WELCOME TO BUS BOOKING ASSISTANT (Paragraph Mode)")
    print("=" * 60)
    print("\nProvide all your requirements in one go!\n")
    print("Example:")
    print("'I want to book 2 AC Sleeper tickets from Mumbai to Pune")
    print("for tomorrow evening around 7 PM. Budget is 800-1000 per ticket.")
    print("No operator preference. One-way trip. Name: John, Phone: 9876543210'\n")
    print("-" * 60)

    user_input = input("\nEnter your booking requirements:\n\n").strip()

    if not user_input or len(user_input) < 20:
        print("\n❌ Input too short or empty. Please provide more details.")
        retry = input("\nTry again? (y/n): ").strip().lower()
        if retry == "y":
            return paragraph_booking()
        else:
            return None

    print("\n" + "=" * 60)
    print("📋 PROCESSING YOUR REQUEST...")
    print("=" * 60)

    # The paragraph itself becomes the main query
    result = process_booking(user_input)
    return result


# ==========================================
# MAIN MENU
# ==========================================

def main():
    """
    Main entry point with mode selection menu.
    """

    print("\n" + "=" * 60)
    print("🚌 BUS BOOKING AGENT v1.0")
    print("=" * 60)
    print("\n🤖 AI-Powered Conversational Booking Assistant")
    print("📍 Supports 100+ routes across India (simulation)")
    print("💡 Built with CrewAI & GPT-4\n")
    print("-" * 60)
    print("\nChoose your booking mode:\n")
    print("1. Interactive Mode (Step-by-step questions)")
    print("2. Paragraph Mode (Provide all details at once)")
    print("3. Exit")
    print("-" * 60)

    choice = input("\nEnter your choice (1-3): ").strip()

    if choice == "1":
        result = interactive_booking()
    elif choice == "2":
        result = paragraph_booking()
    elif choice == "3":
        print("\n👋 Thank you for using Bus Booking Agent!")
        print("⭐ If you found this helpful, please star on GitHub!")
        print("🐛 Found a bug? Open an issue on GitHub\n")
        return
    else:
        print("\n❌ Invalid choice. Please enter 1, 2, or 3.")
        retry = input("\nTry again? (y/n): ").strip().lower()
        if retry == "y":
            main()
        return

    # Display Result
    if result:
        print("\n" + "=" * 60)
        print("✅ BOOKING RESULT (Simulation)")
        print("=" * 60)
        print(result)
        print("\n" + "=" * 60)

        another = input(
            "\nWould you like to make another booking? (y/n): "
        ).strip().lower()
        if another == "y":
            main()
        else:
            print("\n👋 Thank you for using Bus Booking Agent!")
            print("⭐ Don't forget to star the project on GitHub!")
    else:
        print("\n" + "=" * 60)
        print("❌ BOOKING COULD NOT BE PROCESSED")
        print("=" * 60)
        print("\nThe booking request could not be completed.")

        retry = input("\nWould you like to try again? (y/n): ").strip().lower()
        if retry == "y":
            main()
        else:
            print("\n👋 Thank you for trying Bus Booking Agent!")


# ==========================================
# ENTRY POINT
# ==========================================

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Booking cancelled by user.")
        print("👋 Thank you for using Bus Booking Agent!")
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {str(e)}")
        print("Please report this issue on GitHub with the error message above.")
