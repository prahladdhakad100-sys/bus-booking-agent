from crewai import Task

def create_booking_tasks(user_query):
    """Create the task workflow for bus ticket booking"""
    
    # Task 1: Collect booking information
    collect_info_task = Task(
        description=f"""
        User Query: {user_query}
        
        Your task is to collect ALL required booking information through a 
        friendly, conversational interaction:
        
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
        
        CONVERSATION GUIDELINES:
        - Ask 1-2 questions at a time
        - Be friendly and conversational
        - Provide examples for ranges
        - Clarify unclear information
        - Don't assume - always confirm
        
        Continue the conversation until you have collected all required details.
        """,
        
        expected_output="""
        A structured summary of all collected information in this format:
        
        BOOKING DETAILS:
        - Route: [Departure] → [Destination]
        - Date: [Travel Date]
        - Departure Time: [Time/Window]
        - Seat Type: [Type]
        - Budget: [Amount] per ticket
        - Passengers: [Count]
        - Operator Preference: [Name or "No preference"]
        - Trip Type: [One-way/Round trip]
        - Return Date: [Date if round trip]
        - Contact: [Name, Phone/Email if provided]
        """,
        
        agent=bus_booking_agent
    )
    
    # Task 2: Validate information
    validate_info_task = Task(
        description="""
        Review the collected booking information for:
        
        1. Completeness (all required fields present)
        2. Logical consistency (dates make sense, route is valid)
        3. Reasonable expectations (budget matches seat type)
        4. Missing or ambiguous details
        
        If anything is missing or unclear, flag it for clarification.
        If everything is complete and valid, approve for search.
        """,
        
        expected_output="""
        Validation Report:
        - Status: COMPLETE or INCOMPLETE
        - Missing Fields: [List any missing information]
        - Issues: [List any logical inconsistencies]
        - Recommendations: [Suggestions if any]
        """,
        
        agent=info_validator_agent,
        context=[collect_info_task]
    )
    
    # Task 3: Present bus options
    present_options_task = Task(
        description="""
        Based on the validated booking information, present 3-5 suitable bus 
        options. Since this is a simulation, create realistic example options 
        that match the user's criteria.
        
        For each option, include:
        - Bus operator name
        - Departure time → Arrival time
        - Seat type
        - Price per ticket
        - Boarding point (if relevant)
        
        IMPORTANT: Clearly state these are example options for planning purposes.
        
        Present options in a clear, numbered list for easy comparison.
        Ask the user which option they prefer (by number).
        """,
        
        expected_output="""
        BUS OPTIONS (Examples for Planning):
        
        Option 1:
        - Operator: [Name]
        - Timing: [Departure] → [Arrival]
        - Seat: [Type]
        - Price: ₹[Amount] per ticket
        - Boarding: [Location]
        
        [Repeat for 3-5 options]
        
        "Which option would you like to choose? (Enter option number)"
        """,
        
        agent=bus_search_agent,
        context=[validate_info_task]
    )
    
    # Task 4: Final confirmation
    final_confirmation_task = Task(
        description="""
        After the user selects an option, create a complete booking summary 
        and ask for final confirmation.
        
        Include:
        - All trip details
        - Selected bus option
        - Total cost calculation
        - Contact information
        - Next steps in a real booking system
        
        Ask: "Should I confirm this as your final booking plan?"
        
        If confirmed, provide clear next steps.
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
        - Bus Number: [Number]
        
        PASSENGER DETAILS:
        - Count: [Number]
        - Contact: [Name]
        - Phone/Email: [Contact]
        
        PRICING:
        - Price per ticket: ₹[Amount]
        - Total for [X] passengers: ₹[Total]
        
        ═══════════════════════════════════════
        
        NEXT STEPS (In real system):
        1. You would be redirected to payment gateway
        2. After payment, ticket would be sent via SMS/Email
        3. You'd receive boarding pass and travel instructions
        
        Thank you for using our booking assistance!
        """,
        
        agent=bus_booking_agent,
        context=[present_options_task]
    )
    
    return [
        collect_info_task,
        validate_info_task,
        present_options_task,
        final_confirmation_task
    ]