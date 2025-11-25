import os
from dotenv import load_dotenv

# Load environment variables first
load_dotenv()
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import json
import yfinance as yf
import pandas as pd
from utils.logger import logger
from agents.adk_orchestrator import process_adk_query
from memory.user_context import UserContext
from memory.vector_store import vector_memory
from memory.event_log import EventLog

app = FastAPI(title="TIMELENS API", version="1.0")

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    query: str
    session_id: str = "demo_session"

@app.get("/")
async def root():
    return {"message": "TIMELENS API is running"}

@app.post("/api/chat")
async def chat(request: QueryRequest):
    logger.info(f"Received query: {request.query} (Session: {request.session_id})")
    try:
        # Use ADK Runner
        response = await process_adk_query(request.query, session_id=request.session_id)
        return {"response": response}
    except Exception as e:
        logger.error(f"Error processing query: {e}")
        # Fallback if ADK fails (e.g. API Key issue)
        return {"response": "I'm having trouble connecting to my brain (ADK Error). Please check API keys."}

@app.get("/api/memory/overview")
async def get_memory_overview():
    try:
        # 1. User Context (Profile, Risk, Portfolio)
        user_context = UserContext()
        profile_data = user_context.get_profile()

        # 2. Recent Semantic Memories (from Vector Store)
        # We'll try to fetch the last 10 items. 
        # Since Chroma doesn't have a simple "latest" without timestamp metadata, 
        # we'll use a generic get() or search.
        try:
            # Fetching raw documents from the collection
            recent_memories_data = vector_memory.collection.get(limit=10)
            recent_memories = recent_memories_data.get("documents", []) if recent_memories_data else []
        except Exception as ve:
            logger.error(f"Error fetching vector memories: {ve}")
            recent_memories = []

        # 3. System Events (from EventLog)
        # Since EventLog is currently ephemeral in this codebase (no persistent file loaded by default),
        # we will check if a log file exists or return a placeholder.
        # In a real scenario, we'd read 'event_log.json' if it existed.
        system_events = []
        if os.path.exists("event_log.json"):
             with open("event_log.json", "r") as f:
                 system_events = json.load(f)

        return {
            "user_profile": profile_data,
            "recent_memories": recent_memories,
            "system_events": system_events
        }
    except Exception as e:
        logger.error(f"Error fetching memory overview: {e}")
        raise HTTPException(status_code=500, detail=str(e))

import json
import yfinance as yf

# ... (imports)

def load_user_portfolio():
    """
    Loads user portfolio from JSON, fetches current prices, and calculates weights.
    Returns a DataFrame with 'Symbol' and 'Weight'.
    """
    try:
        if not os.path.exists("user_portfolio.json"):
            logger.warning("user_portfolio.json not found, using mock data")
            return None

        with open("user_portfolio.json", "r") as f:
            portfolio_data = json.load(f)

        assets = []
        total_value = 0

        for item in portfolio_data:
            if item.get("type") in ["stock", "crypto", "etf"]:
                symbol = item.get("symbol")
                if not symbol:
                    continue

                # Symbol Mapping
                if item.get("type") == "crypto":
                    if not symbol.endswith("-USD"):
                        symbol = f"{symbol}-USD"
                
                # Determine Value
                value = 0
                qty = item.get("qty")
                
                # If we have quantity, fetch price to get current value
                if qty:
                    try:
                        ticker = yf.Ticker(symbol)
                        # Try fast_info first
                        price = ticker.fast_info.get('last_price')
                        
                        # Fallback to history
                        if not price:
                            hist = ticker.history(period="1d")
                            if not hist.empty:
                                price = hist['Close'].iloc[-1]
                        
                        # Fallback to info (slower)
                        if not price:
                             price = ticker.info.get('currentPrice') or ticker.info.get('regularMarketPrice')

                        if price:
                            value = float(qty) * price
                    except Exception as e:
                        logger.warning(f"Could not fetch price for {symbol}: {e}")
                
                # Fallback to explicit value in file if fetch failed or no qty
                if value == 0:
                    # Check for 'value' or 'value_in_rs' (assuming 1:1 for simplicity or just taking the number)
                    # Ideally we'd convert currency, but for risk weights, we just need relative magnitude.
                    val = item.get("value") or item.get("value_in_rs") or item.get("cost_basis")
                    if val:
                        value = float(val)

                if value > 0:
                    assets.append({"Symbol": symbol, "Value": value})
                    total_value += value

        if not assets:
            return None

        # Calculate Weights
        df = pd.DataFrame(assets)
        df['Weight'] = df['Value'] / total_value
        return df[['Symbol', 'Weight']]

    except Exception as e:
        logger.error(f"Error loading portfolio: {e}")
        return None

@app.get("/api/portfolio/risk")
async def get_portfolio_risk():
    try:
        portfolio_df = load_user_portfolio()
        
        if portfolio_df is None or portfolio_df.empty:
            return {
                "risk_score": None, 
                "volatility": None, 
                "var_95": None,
                "message": "No portfolio data available."
            }
        
        from agents.risk_engine import RiskEngine
        risk_engine = RiskEngine()
        risk_data = await risk_engine.calculate_portfolio_risk(portfolio_df)
        return risk_data
    except Exception as e:
        logger.error(f"Error fetching portfolio risk: {e}")
        raise HTTPException(status_code=500, detail=str(e))

class SimulationRequest(BaseModel):
    scenario: str

@app.post("/api/portfolio/simulation")
async def run_portfolio_simulation(request: SimulationRequest):
    try:
        portfolio_df = load_user_portfolio()
        
        if portfolio_df is None or portfolio_df.empty:
             return {"result": "No portfolio data available for simulation."}
        
        from agents.risk_engine import RiskEngine
        risk_engine = RiskEngine()
        result = await risk_engine.run_simulation(request.scenario, portfolio_df)
        return {"result": result}
    except Exception as e:
        logger.error(f"Error running simulation: {e}")
        raise HTTPException(status_code=500, detail=str(e))

import shutil
import glob

@app.post("/api/reset")
async def reset_data():
    try:
        files_to_delete = [
            "user_portfolio.json",
            "user_data.json",
            "user_preferences.json",
            "event_log.json"
        ]
        
        dirs_to_delete = [
            "chroma_db"
        ]
        
        # Delete specific files
        for file in files_to_delete:
            if os.path.exists(file):
                try:
                    os.remove(file)
                    logger.info(f"Deleted: {file}")
                except Exception as e:
                    logger.error(f"Error deleting {file}: {e}")

        # Delete directories
        for directory in dirs_to_delete:
            if os.path.exists(directory):
                try:
                    shutil.rmtree(directory)
                    logger.info(f"Deleted directory: {directory}")
                except Exception as e:
                    logger.error(f"Error deleting directory {directory}: {e}")

        # Delete log files
        for log_file in glob.glob("*.log"):
            try:
                os.remove(log_file)
                logger.info(f"Deleted log: {log_file}")
            except Exception as e:
                logger.error(f"Error deleting log {log_file}: {e}")

        return {"message": "Data reset complete"}
    except Exception as e:
        logger.error(f"Error resetting data: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
