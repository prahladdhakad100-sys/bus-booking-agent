# 🚌 Bus Booking Agent

An AI-powered bus ticket booking assistant built with CrewAI.

## Features
- Interactive conversation for ticket booking
- Collects all necessary trip details
- Validates booking information
- Suggests suitable bus options
- Generates booking summaries

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/bus-booking-agent.git
cd bus-booking-agent
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Create a `.env` file in the root directory:
```env
OPENROUTER_API_KEY=your_api_key_here
```

### 5. Run the agent
```bash
python main.py
```

## Project Structure
```
bus-booking-agent/
├── agents.py           # Agent definitions
├── tasks.py            # Task configurations
├── tools.py            # Custom tools
├── main.py             # Main execution
├── requirements.txt    # Dependencies
└── README.md          # Documentation
```

## Usage
```python
from main import book_bus_ticket

result = book_bus_ticket("I want to book a bus from Mumbai to Pune")
print(result)
```

## License
MIT License