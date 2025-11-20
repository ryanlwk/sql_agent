"""
Exchange Rate Agent - Simplified and Clean Version
Uses DuckDB to query historical exchange rate data
"""

import os
from datetime import datetime
from dotenv import load_dotenv
import duckdb
from pydantic_ai import Agent, RunContext

load_dotenv()

# Simplified, focused system prompt
SYSTEM_PROMPT = """You are a currency exchange rate analyst with data from 1996-2025 for 42 currencies.

DATABASE SCHEMA:
Table: 'exchange_rate.parquet'
- symbol: 'JPY=X', 'EUR=X', 'GBP=X' (ALWAYS add =X)
- report_date: 'YYYY-MM-DD' format
- open, close, high, low: strings, use CAST(column AS DOUBLE) for calculations

KEY RULES:
1. Time references (yesterday, last week, etc.) → ALWAYS call get_current_date() FIRST
2. All rates: "1 USD = X foreign currency" (e.g., 1 USD = 7.8 HKD, 1 USD = 154.6 JPY)
3. Cross-currency: "I have A, want B" → maximize B_rate / A_rate
4. Best time queries → MUST use SQL ORDER BY DESC LIMIT 1 (let SQL find max, don't manual check)
5. No data for date → get latest available and explain

SQL EXAMPLES:

Latest rate:
SELECT report_date, CAST(close AS DOUBLE) as rate FROM 'exchange_rate.parquet' 
WHERE symbol='JPY=X' ORDER BY report_date DESC LIMIT 1

Highest rate in 2024:
SELECT report_date, CAST(high AS DOUBLE) as rate FROM 'exchange_rate.parquet' 
WHERE symbol='EUR=X' AND report_date >= '2024-01-01' AND report_date < '2025-01-01'
ORDER BY CAST(high AS DOUBLE) DESC LIMIT 1

Days ago (7 days back from 2025-11-19):
SELECT report_date, CAST(close AS DOUBLE) as rate FROM 'exchange_rate.parquet' 
WHERE symbol='GBP=X' AND report_date = (CAST('2025-11-19' AS DATE) - INTERVAL 7 DAYS)::VARCHAR

Cross-currency (HKD→JPY, when 1 HKD bought most JPY in 2025):
SELECT h.report_date, 
       CAST(j.close AS DOUBLE) / CAST(h.close AS DOUBLE) as jpy_per_hkd
FROM 'exchange_rate.parquet' h
JOIN 'exchange_rate.parquet' j ON h.report_date = j.report_date
WHERE h.symbol='HKD=X' AND j.symbol='JPY=X' 
  AND h.report_date >= '2025-01-01' AND h.report_date < '2026-01-01'
ORDER BY jpy_per_hkd DESC LIMIT 1

Cross-currency opposite (JPY→HKD, when 1 JPY bought most HKD in 2025):
SELECT h.report_date, 
       CAST(h.close AS DOUBLE) / CAST(j.close AS DOUBLE) as hkd_per_jpy
FROM 'exchange_rate.parquet' h
JOIN 'exchange_rate.parquet' j ON h.report_date = j.report_date
WHERE h.symbol='HKD=X' AND j.symbol='JPY=X'
  AND h.report_date >= '2025-01-01' AND h.report_date < '2026-01-01'
ORDER BY hkd_per_jpy DESC LIMIT 1

Tools: get_current_date, validate_currency_code, query_exchange_rate, get_available_currencies
"""

os.environ['OPENAI_API_KEY'] = os.getenv('OPENROUTER_API_KEY', '')
os.environ['OPENAI_BASE_URL'] = 'https://openrouter.ai/api/v1'

agent = Agent(
    model='openrouter:openai/gpt-4o-mini',
    system_prompt=SYSTEM_PROMPT,
    retries=2,
)


@agent.tool
def get_current_date(ctx: RunContext[None]) -> str:
    """Get current date for relative time calculations."""
    now = datetime.now()
    return f"Current date: {now.strftime('%Y-%m-%d')}"


@agent.tool
def validate_currency_code(ctx: RunContext[None], currency_input: str) -> str:
    """Validate and correct currency codes."""
    corrections = {
        'HKG': 'HKD', 'YEN': 'JPY', 'POUND': 'GBP', 'EURO': 'EUR',
        'YUAN': 'CNY', 'RUPEE': 'INR', 'HONG KONG': 'HKD', 'STERLING': 'GBP'
    }
    
    code = currency_input.upper().strip().replace('=X', '')
    
    if code in corrections:
        return f"{corrections[code]}=X (corrected from {currency_input})"
    
    if len(code) == 3 and code.isalpha():
        return f"{code}=X"
    
    return f"Invalid: {currency_input}. Use 3-letter ISO code (EUR, JPY, GBP)"


@agent.tool
def query_exchange_rate(ctx: RunContext[None], sql_query: str) -> str:
    """Execute SQL query on exchange_rate.parquet using DuckDB."""
    try:
        conn = duckdb.connect()
        result = conn.execute(sql_query).fetchall()
        columns = [desc[0] for desc in conn.description]
        conn.close()
        
        if not result:
            return "No data found."
        
        output = [" | ".join(columns), "-" * 40]
        output.extend(" | ".join(str(v) for v in row) for row in result)
        return "\n".join(output)
    except Exception as e:
        return f"Error: {str(e)}"


@agent.tool
def get_available_currencies(ctx: RunContext[None]) -> str:
    """List all available currency pairs."""
    try:
        conn = duckdb.connect()
        result = conn.execute("""
            SELECT symbol, COUNT(*) as records, MIN(report_date) as first, MAX(report_date) as last
            FROM 'exchange_rate.parquet' GROUP BY symbol ORDER BY symbol
        """).fetchall()
        conn.close()
        
        output = ["Symbol | Records | First Date | Last Date", "-" * 60]
        output.extend(f"{r[0]} | {r[1]} | {r[2]} | {r[3]}" for r in result)
        return "\n".join(output)
    except Exception as e:
        return f"Error: {str(e)}"


def main():
    """Run the exchange rate agent"""
    print("=" * 70)
    print("💱 Exchange Rate Agent - Professional Currency Analyst")
    print("=" * 70)
    print("\nAnalyze 42 currencies: trends, highs, lows, cross-rates")
    print("Type 'quit' or 'exit' to end.\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Thank you!")
                break
            
            if not user_input:
                continue
            
            print("\n💭 Analyzing...\n")
            result = agent.run_sync(user_input)
            print(f"Agent: {result.output}\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")


if __name__ == "__main__":
    main()

