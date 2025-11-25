import asyncio
import json
import logging
import os
from dotenv import load_dotenv
from agents.adk_orchestrator import process_adk_query
from agents.testing_agent import TestingAgent

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("GoldenSetTest")

# File paths
GOLDEN_SET_FILE = "golden_set.json"
RESULTS_FILE = "validation_results.txt"
AI_REPORT_FILE = "ai_validation_report.json"

def log(message):
    print(message)
    with open(RESULTS_FILE, "a", encoding="utf-8") as f:
        f.write(message + "\n")

async def run_validation():
    # Initialize Testing Agent
    judge = TestingAgent()
    
    # Load Golden Set
    with open(GOLDEN_SET_FILE, "r") as f:
        golden_set = json.load(f)
        
    examples = golden_set.get("golden_set_examples", [])
    log(f"Found {len(examples)} examples. Running AI validation...")
    
    # Clear previous results
    open(RESULTS_FILE, "w").close()
    
    passed = 0
    failed = 0
    ai_results = []

    # Run ALL tests (or a large subset)
    # Group by capability to ensure coverage
    by_capability = {}
    for ex in examples:
        cap = ex.get("capability", "general")
        if cap not in by_capability:
            by_capability[cap] = []
        by_capability[cap].append(ex)
        
    test_subset = []
    for cap in by_capability:
        test_subset.extend(by_capability[cap][:5]) # 5 per capability
        
    log(f"Running {len(test_subset)} representative tests (5 per capability)...")
    
    for i, example in enumerate(test_subset):
        user_query = example["user"]
        expected_response = example["agent"]
        capability = example.get("capability", "unknown")
        
        log(f"\n--- Test {i+1}/{len(test_subset)}: {capability} ---")
        log(f"User: {user_query}")
        log(f"Expected: {expected_response[:100]}...")
        
        try:
            # Get Actual Response
            actual_response = await process_adk_query(user_query, session_id=f"test_session_{i}")
            log(f"Actual: {actual_response[:100]}...")
            
            # AI Validation
            validation = judge.validate_response(user_query, expected_response, actual_response)
            
            result_entry = {
                "id": i+1,
                "capability": capability,
                "query": user_query,
                "expected": expected_response,
                "actual": actual_response,
                "passed": validation["pass"],
                "score": validation["score"],
                "reason": validation["reason"]
            }
            ai_results.append(result_entry)
            
            if validation["pass"]:
                log(f"✅ PASS (Score: {validation['score']}/10)")
                passed += 1
            else:
                log(f"❌ FAIL (Score: {validation['score']}/10)")
                log(f"Reason: {validation['reason']}")
                failed += 1
                
        except Exception as e:
            log(f"❌ ERROR: {str(e)}")
            failed += 1
            ai_results.append({
                "id": i+1,
                "capability": capability,
                "query": user_query,
                "error": str(e),
                "passed": False
            })

    # Save detailed AI report
    with open(AI_REPORT_FILE, "w", encoding="utf-8") as f:
        json.dump(ai_results, f, indent=2)
        
    log(f"\n=== AI Validation Summary ===")
    log(f"Total Tests: {len(test_subset)}")
    log(f"Passed: {passed}")
    log(f"Failed: {failed}")
    log(f"Pass Rate: {passed/len(test_subset)*100:.1f}%")
    log(f"Detailed report saved to {AI_REPORT_FILE}")

if __name__ == "__main__":
    asyncio.run(run_validation())
