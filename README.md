# HEERO AI Customer Support Chatbot

An AI-powered customer support chatbot built using Python, Google Gemini API and Streamlit. It answers customer questions using a predefined company knowledge base and maintains conversation context.

# Live Demo:#
https://heero-ai-customer-support-chatbot-vfbfyafok57yxze7sdbiuz.streamlit.app/

## Features

- AI-powered responses using Google Gemini.
- Company FAQ knowledge base.
- Context-aware follow-up conversations.
- Responses grounded in company-provided information.
- Handles questions outside the available knowledge base.
- Streamlit web-based chat interface.
- Chat history and clear-chat functionality.
- Basic API error handling and empty-input validation.

## Technology Stack

- Python
- Google Gemini API
- Google GenAI Python SDK
- Streamlit
- python-dotenv

## Project Structure

```text
project-1-customer-support-bot/
├── app.py
├── chatbot.py
├── knowledge_base.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project directory:

```text
GEMINI_API_KEY=your_api_key_here
```

5. Start the application:

```bash
streamlit run app.py
```

## Usage

Open the local URL displayed in your terminal and start asking questions about orders, delivery, returns and refunds.

## Security

The Gemini API key is stored in a local `.env` file and excluded from Git tracking through `.gitignore`.

## Project Status

Functional prototype. The application uses a predefined demonstration knowledge base and does not connect to a live order-management system or customer database.

## Author

Developed as an AI application portfolio project.
