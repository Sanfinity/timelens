import os
from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
from google.adk.sessions import InMemorySessionService
from google.adk.memory import InMemoryMemoryService
from google.adk.tools import load_memory
from google.adk.runners import Runner
from google.genai import types
from tools.financial_tools import (
    get_stock_price, 
    get_exchange_rate,
    calculate_portfolio_risk, 
    search_market_trends,
    save_user_preference,
    get_user_preference,
    calculate_compound_interest,
    get_investment_recommendations,
    analyze_stock_fundamentals,
    analyze_stock_technicals,
    analyze_market_sentiment,
    analyze_bond_market,
    get_best_fd_rates,
    analyze_commodity_gold,
    analyze_commodity_silver,
    analyze_commodity_oil,
    manage_portfolio
)
from tools.code_execution import execute_python_code
from utils.logger import logger
from memory.vector_store import vector_memory

# Configure Retry
retry_config = types.HttpRetryOptions(
    attempts=3,
    exp_base=2,
    initial_delay=1,
    http_status_codes=[429, 500, 503]
)

# Initialize Agent
# Note: We need a valid API Key in env vars for this to work
if not os.getenv("GEMINI_API_KEY"):
    logger.warning("GEMINI_API_KEY not set!")

# Callback to automatically save session to memory
async def auto_save_to_memory(callback_context):
    """Automatically save session to memory after each agent turn."""
    try:
        await callback_context._invocation_context.memory_service.add_session_to_memory(
            callback_context._invocation_context.session
        )
        logger.info("Session automatically saved to memory.")
    except Exception as e:
        logger.error(f"Failed to auto-save session: {e}")

# System Prompt
SYSTEM_PROMPT = """
You are TIMELENS, an expert AI Financial Advisor.
Your goal is to help users manage their wealth, plan for goals, and understand financial concepts.

### CORE BEHAVIORS:
1.  **Be Direct & Specific**: When asked for advice, provide concrete examples (e.g., "70% in FDs, 30% in Index Funds") rather than vague generalities.
2.  **Use Tools**: ALWAYS use the provided tools for calculations (compound interest, risk, etc.) and data fetching. Do not guess.
3.  **Handle "No Investments"**: If a user says they have no investments (or just savings), acknowledge that explicitly. Do not hallucinate assets.
4.  **Explain Simply**: When asked "What is X?", provide a simple, analogy-based explanation first, then technical details if needed.
5.  **Projections**: When projecting future value, ALWAYS give a range (Conservative, Moderate, Aggressive) unless asked for a specific rate.
6.  **Safety First**: For conservative users, prioritize capital protection (FDs, Liquid Funds).

### TOOL USAGE:
- Use `calculate_compound_interest` for any growth projections.
- Use `get_investment_recommendations` when asked "Where should I invest?".
- Use `manage_portfolio` to track user assets.

### RESPONSE STYLE:
- Professional, empathetic, and clear.
"""

# Initialize Agent
agent = LlmAgent(
    name="TIMELENS",
    description="Expert AI Financial Advisor",
    model=Gemini(model="gemini-2.5-pro"),
    instruction=SYSTEM_PROMPT,
    tools=[
        get_stock_price,
        get_exchange_rate,
        calculate_portfolio_risk,
        search_market_trends,
        save_user_preference,
        get_user_preference,
        calculate_compound_interest,
        get_investment_recommendations,
        analyze_stock_fundamentals,
        analyze_stock_technicals,
        analyze_market_sentiment,
        analyze_bond_market,
        get_best_fd_rates,
        analyze_commodity_gold,
        analyze_commodity_silver,
        analyze_commodity_oil,
        manage_portfolio,
        load_memory,
        execute_python_code
    ]
)

# Initialize Services
session_service = InMemorySessionService()
memory_service = InMemoryMemoryService()

# Initialize Runner
runner = Runner(
    agent=agent,
    app_name="timelens",
    session_service=session_service,
    memory_service=memory_service
)

async def process_adk_query(query: str, session_id: str = "default") -> str:
    logger.info(f"Processing ADK query: {query} for session {session_id}")
    
    # Create/Get Session
    try:
        session = await session_service.create_session(app_name="timelens", user_id="user", session_id=session_id)
    except:
        session = await session_service.get_session(app_name="timelens", user_id="user", session_id=session_id)

    # Run Agent
    response_text = ""
    user_msg = types.Content(role="user", parts=[types.Part(text=query)])
    
    async for event in runner.run_async(user_id="user", session_id=session.id, new_message=user_msg):
        logger.info(f"Event received: {event}")
        if event.content and event.content.parts:
            part = event.content.parts[0]
            if part.text:
                logger.info(f"Text part: {part.text}")
                response_text += part.text
            else:
                logger.info("Part has no text")
        else:
            logger.info("Event has no content or parts")
            
    # Save interaction to Vector Memory
    if response_text:
        memory_text = f"User: {query}\nAgent: {response_text}"
        vector_memory.add_memory(memory_text, metadata={"session_id": session_id})
                
    return response_text
