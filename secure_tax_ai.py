import re
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def mask_pii(text):
    """Masks Personally Identifiable Information (PII) before sending to an LLM."""
    text = re.sub(r'\d{3}-\d{2}-(\d{4})', r'***-**-\1', text) # Mask SSN
    text = re.sub(r'Client Name: (.*)', r'Client Name: [REDACTED]', text) # Mask Name
    return text

print("--- 1. Reading Raw Tax Document ---")
with open("client_tax_form.txt", "r") as file:
    raw_data = file.read()
print(raw_data)

print("--- 2. Masking PII Locally (Data Privacy) ---")
safe_data = mask_pii(raw_data)
print(safe_data)

print("\n--- 3. Sending Safe Data to AI (Automation) ---")
response = groq_client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a Tax Assistant. Calculate the taxable income from this document. Note: PII has been redacted."},
        {"role": "user", "content": safe_data}
    ],
    model="openai/gpt-oss-120b",
)

print("\n---  AI TAX ANALYSIS ---")
print(response.choices[0].message.content)