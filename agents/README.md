# TIMELENS Agent System

TIMELENS is built on a multi-agent architecture where specialized agents collaborate to provide comprehensive financial foresight.

## 🧠 1. Orchestrator (`adk_orchestrator.py`)
**Role**: The "Brain" and Central Coordinator.
**Type**: Google ADK LLM Agent (Gemini 2.5 Pro).

The Orchestrator is the only agent that interacts directly with the user. It understands natural language queries, breaks them down into sub-tasks, and delegates work to the specialized agents below.

*   **Capabilities**:
    *   Natural Language Understanding (NLU).
    *   Task Delegation (Tool Calling).
    *   Response Synthesis (combining data into insights).
    *   Memory Management (Short-term & Long-term).
*   **Tools**: Access to all other agents via `financial_tools.py`.

---

## 🔭 2. Data Scout (`data_scout.py`)
**Role**: The "Eyes" - Data Ingestion Specialist.
**Type**: Python Class (Deterministic).

Responsible for fetching raw, real-time, and historical financial data from various sources. It ensures the Orchestrator works with accurate numbers.

*   **Capabilities**:
    *   **Stocks**: Real-time prices and historical data (via `yfinance`).
    *   **Crypto**: Cryptocurrency prices (e.g., BTC-USD).
    *   **Bonds**: Bond market data via ETFs (e.g., AGG).
    *   **Mutual Funds**: NAV and performance data.
    *   **Forex**: Currency exchange rates.

---

## 🛡️ 3. Market Sentinel (`market_sentinel.py`)
**Role**: The "Ears" - News & Sentiment Analyst.
**Type**: Python Class + External APIs.

Scans the external environment for qualitative data. It helps answer "Why is the market moving?" by finding news and trends.

*   **Capabilities**:
    *   **Market Trends**: Searches the web for broad market narratives (e.g., "AI sector boom").
    *   **Sentiment Analysis**: Searches for specific news about a stock (e.g., "Nvidia earnings report") to gauge sentiment.
    *   **Tech Stack**: Uses `googlesearch-python` for real-time web results.

---

## ⚖️ 4. Risk Engine (`risk_engine.py`)
**Role**: The "Calculator" - Quantitative Analyst.
**Type**: Python Class (Mathematical).

Performs complex mathematical modeling to assess risk. It takes raw data and turns it into statistical probabilities.

*   **Capabilities**:
    *   **Portfolio Risk**: Calculates Volatility (Standard Deviation) and VaR (Value at Risk).
    *   **Simulation**: Runs Monte Carlo-style simulations (simplified) to project future scenarios.
    *   **Tech Stack**: Uses `numpy` and `pandas` for vectorised calculations on historical data.

---

## 🪞 5. Behavioral Mirror (`behavioral_mirror.py`)
**Role**: The "Psychologist" - User Profiler.
**Type**: Python Class + Persistent Storage.

Observes the user's interactions to build a dynamic profile. It ensures the AI adapts to the user's specific financial personality (e.g., "Conservative Saver" vs. "Aggressive Trader").

*   **Capabilities**:
    *   **Preference Tracking**: Saves explicit details (e.g., "I am 30 years old").
    *   **Implicit Profiling**: Analyzes chat history to infer risk tolerance.
    *   **Persona Injection**: Dynamically updates the Orchestrator's system prompt with the user's profile.
    *   **Storage**: Persists data to `user_preferences.json`.

---

## 💾 Memory Systems
*   **Short-Term**: `InMemorySessionService` (Context within a chat).
*   **Long-Term (Explicit)**: `user_preferences.json` (Key-value pairs).
*   **Long-Term (Semantic)**: `VectorMemory` (ChromaDB) - Remembers concepts and past conversations by meaning.
