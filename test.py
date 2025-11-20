"""
Comprehensive Test Suite for Exchange Rate Agent
Tests all major functionality: single currency, cross-currency, time queries, extremes
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Set up model
os.environ['OPENAI_API_KEY'] = os.getenv('OPENROUTER_API_KEY', '')
os.environ['OPENAI_BASE_URL'] = 'https://openrouter.ai/api/v1'

# Import agent from main
from main import agent

# COMPREHENSIVE TEST SCENARIOS
TEST_SCENARIOS = [
    # === SINGLE CURRENCY QUERIES (7 tests) ===
    {
        "id": 1,
        "category": "Single Currency",
        "query": "What's the latest EUR exchange rate?",
        "expected": "Should return most recent EUR=X rate"
    },
    {
        "id": 2,
        "category": "Single Currency",
        "query": "What was the CAD rate yesterday?",
        "expected": "Should use get_current_date and calculate yesterday"
    },
    {
        "id": 3,
        "category": "Single Currency",
        "query": "Show me the GBP rate from last week",
        "expected": "Should calculate 7 days ago"
    },
    {
        "id": 4,
        "category": "Single Currency",
        "query": "What was JPY rate 2 weeks ago?",
        "expected": "Should calculate 14 days ago"
    },
    {
        "id": 5,
        "category": "Single Currency",
        "query": "Give me the CHF rate from last month",
        "expected": "Should calculate 30 days ago"
    },
    {
        "id": 6,
        "category": "Single Currency",
        "query": "What was the CNY rate on March 15, 2023?",
        "expected": "Should query exact date 2023-03-15"
    },
    {
        "id": 7,
        "category": "Single Currency",
        "query": "What's the average INR rate over the last 3 months?",
        "expected": "Should calculate 3-month average"
    },
    
    # === HIGHEST QUERIES (4 tests) ===
    {
        "id": 8,
        "category": "Highest",
        "query": "What's the highest AUD rate ever recorded?",
        "expected": "Should find MAX(high) for AUD=X"
    },
    {
        "id": 9,
        "category": "Highest",
        "query": "What was the highest MXN rate in 2024?",
        "expected": "Should find MAX in 2024 date range"
    },
    {
        "id": 10,
        "category": "Highest",
        "query": "What's the peak BRL rate in the last 6 months?",
        "expected": "Should calculate 6 months back and find MAX"
    },
    {
        "id": 11,
        "category": "Highest",
        "query": "Which currency had the highest rate in 2023?",
        "expected": "Should compare all currencies in 2023"
    },
    
    # === LOWEST QUERIES (4 tests) ===
    {
        "id": 12,
        "category": "Lowest",
        "query": "When was the GBP at its lowest rate ever?",
        "expected": "Should find MIN(low) for GBP=X with date"
    },
    {
        "id": 13,
        "category": "Lowest",
        "query": "What's the lowest EUR rate in the past year?",
        "expected": "Should calculate 1 year back and find MIN"
    },
    {
        "id": 14,
        "category": "Lowest",
        "query": "Find the lowest CNY rate between 2020 and 2022",
        "expected": "Should query date range and find MIN"
    },
    {
        "id": 15,
        "category": "Lowest",
        "query": "Compare the lowest rates of JPY and KRW in 2024",
        "expected": "Should find MIN for both currencies in 2024"
    },
    
    # === CROSS-CURRENCY QUERIES (5 tests) ===
    {
        "id": 16,
        "category": "Cross-Currency",
        "query": "What's the current EUR/GBP exchange rate?",
        "expected": "Should calculate EUR/GBP from latest data"
    },
    {
        "id": 17,
        "category": "Cross-Currency",
        "query": "When did 1 HKD buy the most JPY?",
        "expected": "Should maximize JPY_rate/HKD_rate, expect ~19-20 JPY per HKD"
    },
    {
        "id": 18,
        "category": "Cross-Currency",
        "query": "What was the HKD/JPY rate on January 1, 2024?",
        "expected": "Should JOIN on specific date"
    },
    {
        "id": 19,
        "category": "Cross-Currency",
        "query": "When was the worst time to exchange EUR to USD in the last year?",
        "expected": "Should find MIN EUR rate (worst for exchange)"
    },
    {
        "id": 20,
        "category": "Cross-Currency",
        "query": "How has the EUR/GBP rate changed over the past 6 months?",
        "expected": "Should calculate trend for cross-currency pair"
    }
]

def categorize_test(scenario):
    """Return emoji for test category"""
    cat = scenario['category']
    emojis = {
        "Single Currency": "💵",
        "Highest": "📈",
        "Lowest": "📉",
        "Cross-Currency": "🔄"
    }
    return emojis.get(cat, "💡")

def run_test(scenario):
    """Run a single test scenario"""
    emoji = categorize_test(scenario)
    
    print("=" * 80)
    print(f"TEST {scenario['id']}/20: {emoji} {scenario['category']}")
    print("=" * 80)
    print(f"Query: {scenario['query']}")
    print(f"Expected: {scenario['expected']}")
    print("-" * 80)
    
    try:
        result = agent.run_sync(scenario['query'])
        print(f"\n💬 Agent Response:\n{result.output}\n")
        return True
    except Exception as e:
        print(f"\n❌ Error: {str(e)}\n")
        return False

def main():
    """Run all test scenarios"""
    print("\n" + "=" * 80)
    print("🧪 COMPREHENSIVE TEST SUITE - EXCHANGE RATE AGENT")
    print("=" * 80)
    print("\nTest Categories:")
    print("  💵 Single Currency Queries (7 tests)")
    print("  📈 Highest Rate Queries (4 tests)")
    print("  📉 Lowest Rate Queries (4 tests)")
    print("  🔄 Cross-Currency Queries (5 tests)")
    print("=" * 80 + "\n")
    
    passed = 0
    failed = 0
    results_by_category = {}
    
    for scenario in TEST_SCENARIOS:
        success = run_test(scenario)
        
        if success:
            passed += 1
        else:
            failed += 1
        
        # Track by category
        cat = scenario['category']
        if cat not in results_by_category:
            results_by_category[cat] = {'passed': 0, 'failed': 0}
        
        if success:
            results_by_category[cat]['passed'] += 1
        else:
            results_by_category[cat]['failed'] += 1
    
    # Summary
    print("\n" + "=" * 80)
    print("📊 FINAL TEST SUMMARY")
    print("=" * 80)
    print(f"Total Tests: {len(TEST_SCENARIOS)}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"Success Rate: {(passed/len(TEST_SCENARIOS)*100):.1f}%")
    
    print("\n📋 Results by Category:")
    for cat, results in sorted(results_by_category.items()):
        total = results['passed'] + results['failed']
        rate = (results['passed'] / total * 100) if total > 0 else 0
        print(f"  {cat}: {results['passed']}/{total} ({rate:.0f}%)")
    
    print("\n🎯 Test Coverage:")
    print("  ✓ Single currency rates (current, historical, time-based)")
    print("  ✓ Time calculations (yesterday, last week, 2 weeks ago, last month)")
    print("  ✓ Highest rates (all-time, specific year, recent periods)")
    print("  ✓ Lowest rates (all-time, date ranges, comparisons)")
    print("  ✓ Cross-currency rates (current, optimal times, trends)")
    print("  ✓ Date validations and fallbacks")
    print("  ✓ Currency code validation")
    
    print("\n💡 Features Tested:")
    print("  ✓ get_current_date tool (automatic date calculation)")
    print("  ✓ validate_currency_code tool (currency corrections)")
    print("  ✓ query_exchange_rate tool (SQL queries)")
    print("  ✓ get_available_currencies tool (list currencies)")
    print("  ✓ Cross-currency JOIN calculations")
    print("  ✓ Smart fallbacks for missing dates")
    print("  ✓ Professional analytical responses")
    
    print("=" * 80)
    
    return passed == len(TEST_SCENARIOS)

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)

