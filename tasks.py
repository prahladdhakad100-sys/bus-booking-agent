# tasks.py

from crewai import Task
from agents import bus_booking_agent, info_validator_agent, bus_search_agent


def create_booking_tasks(user_query: str):
    """Create the task workflow for bus ticket booking."""

    # Task 1: Collect booking information (conversational)
    collect_info_task = Task(
        description=f"""
        You are helping a user plan a bus journey.

        USER INITIAL QUERY:
        {user_query}

        Your task is to collect ALL required booking information through a
        friendly, conversational interaction.

        REQUIRED INFORMATION:
        1. Departure city
        2. Destination city
        3. Travel date
        4. Preferred departure time/window
        5. Seat type (Sitting/Sleeper, AC/Non-AC)
        6. Budget per ticket
        7. Number of passengers
        8. Bus operator preference (if any)
        9. One-way or round trip
        10. Return date (if round trip)
        11. Contact name (optional)
        12. Phone or email (optional)

        CONVERSATION GUIDELINES:
        - Ask 1–2 questions at a time.
        - Be friendly and conversational.
        - Provide examples for ranges (e.g., 'around 800', '600–900').
        - Clarify unclear information.
        - Do not assume critical details; always confirm.
        - If the user already provided something, confirm and refine it instead of repeating.

        Continue the conversation until you have collected all required details.
        """,
        expected_output="""
        BOOKING DETAILS (STRUCTURED):

        - Route: [Departure] → [Destination]
        - Date: [Travel Date]
        - Departure Time: [Time/Window]
        - Seat Type: [Type]
        - Budget: [Amount] per ticket
        - Passengers: [Count]
        - Operator Preference: [Name or "No preference"]
        - Trip Type: [One-way/Round trip]
        - Return Date: [Date if round trip, else "N/A"]
        - Contact: [Name if given]
        - Phone/Email: [Contact if given]
        """,
        agent=bus_booking_agent,
    )

    # Task 2: Validate information
    validate_info_task = Task(
        description="""
        You receive structured booking details.

        Your job is to validate the information for:
        1. Completeness (all required fields present)
        2. Logical consistency (dates make sense, route is valid)
        3. Reasonable expectations (budget vs seat type, route length)
        4. Missing or ambiguous details

        Use common sense for Indian bus travel.

        If anything is missing or unclear, flag it explicitly.
        If everything is complete and valid, mark it as COMPLETE.
        """,
        expected_output="""
        VALIDATION REPORT:

        - Status: COMPLETE or INCOMPLETE
        - Missing Fields: [List any missing or unclear information]
        - Issues: [List any logical inconsistencies or unrealistic expectations]
        - Recommendations: [Short suggestions to fix problems]
        """,
        agent=info_validator_agent,
        context=[collect_info_task],
    )

    # Task 3: Present bus options (uses tools through bus_search_agent)
    present_options_task = Task(
        description="""
        Using the validated booking information, generate 3–5 realistic
        example bus options. You can use your attached tools to:
        - Validate if the route is feasible
        - Search for simulated bus options

        For each option, include:
        - Bus operator name
        - Departure time → Arrival time
        - Seat type
        - Price per ticket
        - Boarding point
        - Any relevant notes (e.g., rating, cancellation policy)

        IMPORTANT:
        - Clearly state that these are EXAMPLE OPTIONS for planning (simulation).
        - Make prices realistic (typically ₹300–₹1500 depending on route/seat).
        - Ensure at least one budget-friendly and one more premium option.
        - Align options with user preferences (route, time window, seat type, budget).

        Present the options in a clear, numbered list.
        Ask the user which option they prefer (by number).
        """,
        expected_output="""
        BUS OPTIONS (Simulation):

        Option 1:
        - Operator: [Name]
        - Timing: [Departure] → [Arrival]
        - Seat: [Type]
        - Price: ₹[Amount] per ticket
        - Boarding: [Location]

        [Repeat for 3–5 options]

        At the end, ask:
        "Which option would you like to choose? (Enter option number, or say none)"
        """,
        agent=bus_search_agent,
        context=[validate_info_task],
    )

    # Task 4: Final confirmation and summary
    final_confirmation_task = Task(
        description="""
        The user has selected one of the simulated bus options (or indicated a preference).

        Your job is to:
        - Combine the original booking details
        - Combine the selected option
        - Create a clear booking summary (SIMULATION ONLY)
        - Calculate the total cost for all passengers
        - Provide next steps for a real-world booking (e.g., go to a bus app/website)

        Then ask for confirmation of the plan (as a final check), but DO NOT
        attempt real payment or ticket generation.
        """,
        expected_output="""
        ═══════════════════════════════════════
        BOOKING SUMMARY (Simulation)
        ═══════════════════════════════════════

        ROUTE DETAILS:
        - From: [Departure City]
        - To: [Destination City]
        - Date: [Travel Date]
        - Departure: [Time]

        BUS DETAILS:
        - Operator: [Name]
        - Seat Type: [Type]
        - Approx. Bus Number or Category: [Label]

        PASSENGER DETAILS:
        - Count: [Number]
        - Contact: [Name if available]
        - Phone/Email: [Contact if available]

        PRICING:
        - Price per ticket: ₹[Amount]
        - Total for [X] passengers: ₹[Total]

        NOTE:
        - This is a planning simulation, not a real ticket.
        - To actually book, use a trusted bus booking website or app.

        Ask:
        "Would you like to keep this as your final booking plan (simulation)?"
        """,
        agent=bus_booking_agent,
        context=[present_options_task],
    )

    return [
        collect_info_task,
        validate_info_task,
        present_options_task,
        final_confirmation_task,
    ]
