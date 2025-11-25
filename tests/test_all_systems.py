import asyncio
import test_scenarios
import test_specialists

async def main():
    print("==========================================")
    print("       RUNNING ALL SYSTEM TESTS           ")
    print("==========================================\n")
    
    print(">>> PART 1: General System Scenarios (Risk, Recommender, Data Scout) <<<")
    await test_scenarios.run_scenarios()
    
    print("\n\n")
    print(">>> PART 2: Specialized Analyst Agents (Fund, Tech, Sent, Bonds, Comm) <<<")
    await test_specialists.test_specialists()
    
    print("\n==========================================")
    print("          ALL TESTS COMPLETED             ")
    print("==========================================")

if __name__ == "__main__":
    asyncio.run(main())
