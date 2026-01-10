from dotenv import load_dotenv
import os

load_dotenv()

print("✅ Testing environment setup...")
print(f"API Key loaded: {'Yes' if os.getenv('OPENROUTER_API_KEY') else 'No'}")
print(f"Key starts with: {os.getenv('OPENROUTER_API_KEY')[:15]}..." if os.getenv('OPENROUTER_API_KEY') else "No key found")

# Test imports
try:
    from crewai import Agent, Task, Crew
    print("✅ CrewAI imported successfully")
except ImportError as e:
    print(f"❌ CrewAI import failed: {e}")

try:
    from langchain_openai import ChatOpenAI
    print("✅ LangChain imported successfully")
except ImportError as e:
    print(f"❌ LangChain import failed: {e}")

print("\n🎉 Setup complete!")