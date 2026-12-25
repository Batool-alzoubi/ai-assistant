
# AI Customer Service Assistant

## Project Overview
This project is an AI-powered customer service chatbot for Tech Solutions.

The assistant helps customers get information about company services, prices, working hours, payment methods, and contact information.

## Main Features
- AI-powered customer support using Gemini.
- Answering questions about company services and prices.
- Conversation memory.
- Intent classification.
- Detecting customer sentiment.
- Extracting important information from messages.
- Saving conversation history.
- Evaluating intent classification accuracy.
- Supporting Arabic and English messages.

## Technologies Used
- Python
- Google Gemini API
- Pydantic
- Python-dotenv
- JSON

## Project Structure
- data: Company information.
- prompts: System and classifier prompts.
- src: Main Python source code.
- tests: Intent evaluation dataset.
- conversations: Saved conversations.
- eval.py: Evaluation script.

## Installation
Install the required packages:

```bash
pip install google-genai python-dotenv pydantic arabic-reshaper python-bidi
```

## Configuration
Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key
MODEL_NAME=gemini-3.5-flash-lite
```

Never share your API key or upload the `.env` file to GitHub.

## Evaluation
The project includes 25 test messages to evaluate intent classification.

The evaluation script compares classifier versions V1 and V2 and calculates accuracy.

## Project Status
The project is under development.
