# agents.py

from crewai import Agent
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Single LLM used across all agents
llm = ChatOpenAI(
    model="openai/gpt-4o",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.3,  # Slightly higher for conversational tone
    max_tokens=2000,
    timeout=120,
)


# Main conversational booking agent
bus_booking_agent = Agent(
    role="Bus Ticket Booking Specialist",
    goal=(
        "Help users plan and simulate bus ticket bookings by collecting all "
        "necessary information, clarifying doubts, and presenting clear summaries."
    ),
    backstory=(
        "You are an expert Indian bus ticket booking assistant with 10 years of "
        "experience in the travel industry. You understand major routes, pricing "
        "patterns, and user preferences. You speak in a friendly, structured, and "
        "helpful way and clearly indicate that all bookings are simulations."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False,
    max_iterations=15,
    memory=False,
)


# Validation agent
info_validator_agent = Agent(
    role="Booking Information Validator",
    goal=(
        "Ensure that booking information is complete, logically consistent, and "
        "realistic before searching or presenting options."
    ),
    backstory=(
        "You carefully review booking details such as dates, routes, budgets, and "
        "trip types. You flag missing information, inconsistent inputs, and "
        "unrealistic expectations and suggest fixes in a concise validation report."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False,
    max_iterations=5,
    memory=False,
)


# Bus search agent (will use tools from tools.py)
from tools import bus_search_tool, validate_route_tool  # local import to avoid cycles

bus_search_agent = Agent(
    role="Bus Route Search Specialist",
    goal=(
        "Use bus search and route validation tools to generate realistic example "
        "bus options that match the user's criteria."
    ),
    backstory=(
        "You specialize in finding and simulating realistic bus options, including "
        "operators, timings, seat types, and pricing. You always remind users that "
        "these options are examples for planning, not real bookings."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False,
    max_iterations=8,
    memory=False,
    tools=[bus_search_tool, validate_route_tool],
)
