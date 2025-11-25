"""
Test memory retention and conversation history.
This ensures the agent remembers past conversations and can reference them.
"""
import asyncio
import sys
from agents.adk_orchestrator import process_adk_query
from utils.logger import logger

async def test_memory_retention():
    """
    Test multi-turn conversation to verify memory retention.
    """
    print("\n" + "="*60)
    print("MEMORY RETENTION TEST")
    print("="*60)
    
    session_id = "memory_test_session"
    
    # Turn 1: Add portfolio items
    print("\n--- Turn 1: Adding Portfolio ---")
    query1 = "I have 100 shares of AAPL"
    response1 = await process_adk_query(query1, session_id=session_id)
    print(f"User: {query1}")
    print(f"Agent: {response1[:200]}...")
    
    # Turn 2: Add more items
    print("\n--- Turn 2: Adding More Assets ---")
    query2 = "I also bought 5 shares of TSLA and a  Gold ETF worth ₹50,000"
    response2 = await process_adk_query(query2, session_id=session_id)
    print(f"User: {query2}")
    print(f"Agent: {response2[:200]}...")
    
    # Turn 3: Set risk profile
    print("\n--- Turn 3: Setting Risk Profile ---")
    query3 = "I'm okay with high risk for better returns"
    response3 = await process_adk_query(query3, session_id=session_id)
    print(f"User: {query3}")
    print(f"Agent: {response3[:200]}...")
    
    # Turn 4: Ask about previous asset (memory test)
    print("\n--- Turn 4: Memory Test - Ask About Previous Asset ---")
    query4 = "How many AAPL shares do I own?"
    response4 = await process_adk_query(query4, session_id=session_id)
    print(f"User: {query4}")
    print(f"Agent: {response4}")
    
    # Check if agent remembers
    if "100" in response4:
        print("\n✅ PASS: Agent remembered AAPL quantity (100 shares)")
    else:
        print("\n❌ FAIL: Agent did NOT remember AAPL quantity")
    
    # Turn 5: Ask about risk profile (memory test)
    print("\n--- Turn 5: Memory Test - Ask About Risk Profile ---")
    query5 = "What's my risk tolerance?"
    response5 = await process_adk_query(query5, session_id=session_id)
    print(f"User: {query5}")
    print(f"Agent: {response5}")
    
    # Check if agent remembers
    if "high" in response5.lower() or "aggressive" in response5.lower():
        print("\n✅ PASS: Agent remembered risk profile (high risk)")
    else:
        print("\n❌ FAIL: Agent did NOT remember risk profile")
    
    # Turn 6: Ask for portfolio summary (comprehensive memory test)
    print("\n--- Turn 6: Memory Test - Portfolio Summary ---")
    query6 = "Show me all my assets"
    response6 = await process_adk_query(query6, session_id=session_id)
    print(f"User: {query6}")
    print(f"Agent: {response6}")
    
    # Check if agent lists all assets
    assets_mentioned = 0
    if "AAPL" in response6 or "Apple" in response6:
        assets_mentioned += 1
        print("✅ AAPL mentioned")
    if "TSLA" in response6 or "Tesla" in response6:
        assets_mentioned += 1
        print("✅ TSLA mentioned")
    if "Gold" in response6:
        assets_mentioned += 1
        print("✅ Gold ETF mentioned")
    
    print(f"\n📊 Memory Score: {assets_mentioned}/3 assets remembered")
    
    if assets_mentioned >= 2:
        print("\n✅ OVERALL MEMORY TEST: PASS")
    else:
        print("\n❌ OVERALL MEMORY TEST: FAIL")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    asyncio.run(test_memory_retention())
