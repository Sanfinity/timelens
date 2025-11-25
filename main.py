import os
from dotenv import load_dotenv

# Load environment variables first
load_dotenv()
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from utils.logger import logger
from agents.adk_orchestrator import process_adk_query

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

@app.get("/api/portfolio/risk")
async def get_portfolio_risk():
    try:
        # In a real app, we'd fetch the user's portfolio from a database
        # For now, we'll use a mock portfolio
        mock_portfolio = pd.DataFrame({
            'Symbol': ['AAPL', 'GOOGL', 'MSFT', 'AMZN'],
            'Weight': [0.25, 0.25, 0.25, 0.25]
        })
        
        from agents.risk_engine import RiskEngine
        risk_engine = RiskEngine()
        risk_data = await risk_engine.calculate_portfolio_risk(mock_portfolio)
        return risk_data
    except Exception as e:
        logger.error(f"Error fetching portfolio risk: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
