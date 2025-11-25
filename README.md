# TIMELENS

TIMELENS is a financial foresight AI agent designed to help users analyze stock market trends, assess portfolio risk, and remember user preferences for personalized advice.

*   **Robust Error Handling**: Improved agent instructions to ensure consistent responses after tool usage.
*   **Advanced AI**: Powered by Google's **Gemini 2.5 Pro** model for superior reasoning and financial advice.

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

*   `agents/`: ADK agent definitions (`adk_orchestrator.py`) and specialized agents.
*   `tools/`: Tool implementations (`financial_tools.py`).
*   `frontend/`: React-based user interface.
*   `tests/`: Test scripts and golden set validation.
*   `main.py`: FastAPI backend server.
