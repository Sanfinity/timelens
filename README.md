# TIMELENS

TIMELENS is a financial foresight AI agent designed to help users analyze stock market trends, assess portfolio risk, and remember user preferences for personalized advice.

## Features

*   **Financial Analysis**: Fetches real-time stock prices and currency exchange rates.
*   **Risk Assessment**: Calculates portfolio risk scores (mock implementation).
*   **Market Trends**: Searches for current market news.
*   **Persistent Memory**: Remembers user preferences (e.g., favorite stocks, risk tolerance) across sessions using a local JSON store.
*   **Multi-Session UI**: Supports multiple concurrent chat sessions with distinct histories.
*   **Agentic Workflow**: Powered by Google's ADK (Agent Development Kit) and Gemini models.

## Recent Updates

*   **Multi-Session Support**: Added a sidebar to create, switch, rename, and delete chat sessions.
*   **Persistent Preferences**: Migrated from ephemeral memory to file-based persistence (`user_preferences.json`), ensuring user details are saved across server restarts.
*   **Frontend Persistence**: Chat history is automatically saved to the browser's `localStorage`.
*   **Robust Error Handling**: Improved agent instructions to ensure consistent responses after tool usage.

## Setup & Running

### Prerequisites

*   Python 3.10+
*   Node.js 16+
*   Google Gemini API Key

### Backend

1.  Create a virtual environment:
    ```bash
    python -m venv venv
    source venv/bin/activate  # or venv\Scripts\activate on Windows
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Set up `.env` file with `GEMINI_API_KEY`.
4.  Run the server:
    ```bash
    python main.py
    ```

### Frontend

1.  Navigate to the frontend directory:
    ```bash
    cd frontend
    ```
2.  Install dependencies:
    ```bash
    npm install
    ```
3.  Run the development server:
    ```bash
    npm run dev
    ```

## Project Structure

*   `agents/`: ADK agent definitions (`adk_orchestrator.py`).
*   `tools/`: Tool implementations (`financial_tools.py`).
*   `frontend/`: React-based user interface.
*   `main.py`: FastAPI backend server.
