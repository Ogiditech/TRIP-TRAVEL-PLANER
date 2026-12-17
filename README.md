# Trip Planning Expert

**An AI travel-planning chatbot** that helps plan flights, stays and itineraries for your next trip.

> Portfolio project, built while learning Azure OpenAI and AI agent development.

## How it works

- A simple chat page (`index.html`) sends your message to the backend
- A **FastAPI** server (`app.py`) passes the conversation to an **Azure OpenAI** model with instructions that set its role: *a travel-planning expert for flights, stays and itineraries*
- The reply is shown in the chat window

## Tech stack

Python · FastAPI · Azure OpenAI · HTML / CSS / JavaScript

## Getting started

```bash
pip install -r requirements.txt
```

Create a `.env` file with your Azure OpenAI details:

```
AZURE_ENDPOINT=
AZURE_DEPLOYMENT=
AZURE_API_KEY=
```

Then start the server and open http://localhost:8000:

```bash
uvicorn app:app --reload
```

## Author

Built by **Samuel Gideon Omurok** — [GitHub](https://github.com/Ogiditech) · [LinkedIn](https://www.linkedin.com/in/samuel-gideon-omurok-426749212)
