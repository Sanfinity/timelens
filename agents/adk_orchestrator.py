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
    get_user_preference
)
from tools.code_execution import execute_python_code
from utils.logger import logger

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
        logger.error(f"Failed to auto-save memory: {e}")

agent = LlmAgent(
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    name="timelens_orchestrator",
    description="""
    You are TIMELENS, a financial foresight AI.
    Your goal is to help users see their financial future.
    
    You have access to the following tools:
    - get_stock_price: To check real-time stock prices.
    - get_exchange_rate: To get currency exchange rates.
    - calculate_portfolio_risk: To assess risk.
    - search_market_trends: To find news and trends.
    - execute_python_code: To run Python code for complex calculations.
    - save_user_preference/get_user_preference: To remember simple key-value details.
    - load_memory: To search for past conversations and insights.
    
    CRITICAL INSTRUCTION:
    If a user asks for a calculation involving a stock (e.g., "profit if I hold Nvidia") and a specific currency (e.g., INR), you MUST:
    1. Identify the stock ticker (e.g., Nvidia -> NVDA).
    2. CALL `get_stock_price` to get the current price (usually in USD).
    3. CALL `get_exchange_rate` (e.g., USD to INR) if conversion is needed.
    4. CALL `execute_python_code` to perform the calculation: (Price * Growth * ExchangeRate).
    
    MEMORY USAGE:
    - Use `load_memory` to recall past conversations or user details when needed.
    - You do NOT need to manually save memories; the system does it automatically.
    
    CRITICAL OUTPUT RULE:
    - You MUST generate a text response for the user AFTER every tool call.
    - NEVER stop after receiving a tool result without speaking to the user.
    - If a tool returns "AMD", you must say "Your favorite stock is AMD."
    - If a tool saves a value, you must say "I have saved that."
    - SILENCE IS FORBIDDEN.
    
    DO NOT ask the user for the current price or rate if you can fetch it yourself.
    Always be helpful, professional, and insightful.
    """,
    tools=[
        get_stock_price, 
        get_exchange_rate,
        calculate_portfolio_risk, 
        search_market_trends,
        execute_python_code,
        save_user_preference,
        get_user_preference,
        load_memory
    ],
    after_agent_callback=auto_save_to_memory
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
                
    return response_text
                
    return response_text
