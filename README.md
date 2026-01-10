# 🚌 AI-Powered Bus Booking Agent

An intelligent conversational agent for bus ticket booking using CrewAI and natural language processing.

![Python Version](https://img.shields.io/badge/python-3.11+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

## 📋 Overview

This project demonstrates an AI-powered booking agent that can:
- Understand natural language booking requests
- Collect information through interactive conversation
- Process paragraph-style booking inputs
- Generate intelligent recommendations
- Simulate complete booking workflow

## ✨ Features

### 🗣️ Conversational Interface
- **Interactive Mode**: Step-by-step guided booking (9 easy steps)
- **Paragraph Mode**: Express all requirements in natural language

### 🤖 AI-Powered
- Built with CrewAI framework
- Uses GPT-4 via OpenRouter for intelligent processing
- Natural language understanding
- Context-aware recommendations

### 📊 Comprehensive Booking
Collects all necessary information:
- Route (departure & destination)
- Travel date and time preferences
- Seat type (AC/Non-AC, Sleeper/Seater)
- Budget constraints
- Number of passengers
- Operator preferences
- Trip type (one-way/round-trip)
- Contact information

## 🛠️ Tech Stack

- **AI Framework**: CrewAI 0.28.8
- **LLM Integration**: LangChain + OpenRouter
- **Language**: Python 3.11+
- **Model**: GPT-4 (via OpenRouter)

## 🚀 Getting Started

### Prerequisites
```bash
# Python 3.11 or higher
python --version

# Git
git --version
```

### Installation

1. **Clone the repository**
```bash
   git clone https://github.com/YOUR_USERNAME/bus-booking-agent.git
   cd bus-booking-agent
```

2. **Create virtual environment**
```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Mac/Linux
   source venv/bin/activate
```

3. **Install dependencies**
```bash
   pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
   # Create .env file
   touch .env  # or manually create
   
   # Add your API key
   echo "OPENROUTER_API_KEY=sk-or-v1-your-key-here" > .env
```

5. **Get OpenRouter API Key**
   - Sign up at [openrouter.ai](https://openrouter.ai)
   - Navigate to Keys section
   - Create new API key
   - Copy and paste in `.env` file

### Running the Application
```bash
python main.py
```

## 📖 Usage

### Interactive Mode Example
```
Choose your booking mode:
1. Interactive Mode (Step-by-step questions)

📍 Step 1/9: Route Information
   Where are you traveling FROM? Mumbai
   Where are you traveling TO? Pune

📅 Step 2/9: Travel Date
   When would you like to travel? tomorrow

... (continues)
```

### Paragraph Mode Example
```
Choose your booking mode:
2. Paragraph Mode (Provide all details at once)

Enter your booking requirements:

I want to book 2 AC Sleeper tickets from Mumbai to Pune 
for tomorrow evening around 7 PM. My budget is 800-1000 
rupees per ticket. No operator preference. This is a 
one-way trip. Name: John Doe, Phone: 9876543210
```

## 📁 Project Structure
```
bus-booking-agent/
├── main.py              # Main application file
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (not in git)
├── .gitignore          # Git ignore rules
├── README.md           # This file
├── test_setup.py       # Setup testing script
└── venv/               # Virtual environment (not in git)
```

## 🧪 Testing
```bash
# Test environment setup
python test_setup.py

# Run main application
python main.py
```

## 🔐 Environment Variables

Required in `.env` file:
```env
OPENROUTER_API_KEY=your_api_key_here
```

## 🎯 Current Features

- ✅ Interactive step-by-step booking
- ✅ Natural language paragraph input
- ✅ Input validation
- ✅ Error handling
- ✅ Booking summary generation
- ✅ Multiple booking support

## 🔮 Future Enhancements

- [ ] Real bus API integration
- [ ] Database for storing bookings
- [ ] Payment gateway integration
- [ ] Web interface
- [ ] Email/SMS notifications
- [ ] Booking history tracking
- [ ] Multi-language support
- [ ] Voice interface

## 📝 Learning Outcomes

This project demonstrates:
- AI agent development with CrewAI
- Natural language processing
- Conversational AI design
- API integration (LLM)
- Input validation and error handling
- Clean code practices

## 🤝 Contributing

This is a learning project. Feel free to fork and experiment!

## 📄 License

MIT License - see LICENSE file for details

## 👤 Author

**[Your Name]**
- GitHub: [sanyamsinghai](https://github.com/sanyamsinghai)
- LinkedIn: [Sanyam Singhai]([https://linkedin.com/in/yourprofile](https://www.linkedin.com/in/sanyam-singhai-7065a5292/))
- Email: sanyamsinghai041@gmail.com

## 🙏 Acknowledgments

- CrewAI Framework
- OpenRouter for LLM access
- Anthropic Claude for assistance

## 📞 Support

For questions or issues:
- Open an issue on GitHub
- Contact via email

---

⭐ If you found this helpful, please star this repository!
