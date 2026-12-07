# Secure AI Tax Workflow (End-to-End)

##  Overview
This project is a Proof-of-Concept demonstrating how to securely automate tax document processing using AI. It addresses the critical challenge of data privacy in enterprise AI (e.g., for consulting firms like PwC).

##  The Problem
When automating tax workflows with LLMs, sending raw client data (Names, SSNs) to external APIs (like OpenAI or Groq) violates client confidentiality and data privacy laws (e.g., GDPR).

## The Solution (End-to-End Workflow)
The script `secure_tax_ai.py` performs a complete, secure workflow:
1. **Ingestion:** Reads a local mock tax document (`client_tax_form.txt`).
2. **PII Masking (Local):** Uses Python Regex to mask sensitive data (Names and SSNs) locally *before* the data ever touches the internet.
3. **AI Automation:** Sends only the sanitized financial data to an LLM (Groq/Llama 3) to calculate the taxable income.
4. **Output:** The AI returns the calculation without ever seeing the client's real identity.

##  How to Run
1. Clone the repo and create a virtual environment.
2. Install dependencies: `pip install groq python-dotenv`
3. Create a `.env` file with `GROQ_API_KEY=your_key_here`
4. Run the workflow: `python secure_tax_ai.py`

##  Tech Stack
* **Language:** Python
* **AI:** Groq (Llama 3)
* **Security:** Regex-based PII Redaction
