import os

# Optional AI explanation using OpenAI.
# The main analysis is already completed by Python/Pandas in main.py.
# API key is NOT hard-coded.

try:
    from openai import OpenAI
except ImportError:
    print("OpenAI library is not installed.")
    print("Run: pip install openai")
    raise SystemExit

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("OPENAI_API_KEY was not found.")
    print("Please set your API key as an environment variable.")
    raise SystemExit

client = OpenAI(api_key=api_key)

results = """
Food Delivery Analysis Results:
- Total deliveries: 38964
- Average delivery time: 26.58 minutes
- Highest average traffic delay: Jam traffic at 31.44 minutes
- Distance and delivery time correlation: 0.322
- Slowest weather and traffic combination: Fog + Jam at 36.89 minutes
"""

prompt = f"""
You are a business analyst.

Explain the following food delivery analysis results in simple and clear language.
Give three short recommendations for a food-delivery company.

{results}
"""

response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
)

print("\n===== AI-POWERED BUSINESS EXPLANATION =====\n")
print(response.output_text)
