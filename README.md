# 💱 Exchange Rate Agent

> AI-powered currency exchange rate analyst using natural language queries

**Status:** ✅ Production Ready | **Version:** 2.0  
**Last Updated:** November 20, 2025

---

## 📋 Table of Contents

- [Overview](#overview)
- [Quick Start](#quick-start)
- [Features](#features)
- [Technical Stack](#technical-stack)
- [Usage Examples](#usage-examples)
- [Web Interface](#web-interface)
- [Testing](#testing)
- [Project Structure](#project-structure)
- [Data](#data)
- [API Reference](#api-reference)
- [Troubleshooting](#troubleshooting)

---

## Overview

Exchange Rate Agent is a professional AI-powered analyst that answers natural language questions about currency exchange rates. It analyzes **42 global currencies** from **1996-2025** with **233K+ historical records**.

### Key Capabilities

- 💵 **Single Currency Queries**: Current, historical, and trend analysis
- 🔄 **Cross-Currency Analysis**: 1,722 currency pair combinations
- 📊 **Smart Analytics**: Highest/lowest rates, optimal exchange times
- ⏰ **Auto Date Calculation**: Understands "yesterday", "last week", etc.
- 🌐 **Web Interface**: ChatGPT-style Streamlit UI
- 🎯 **High Accuracy**: 95-100% test success rate

---

## Quick Start

### Prerequisites

- Python 3.12+
- OpenRouter API key

### Installation

```bash
# Clone the repository
cd /Users/rickylo/sql_agent

# Install dependencies (uses uv package manager)
uv sync

# Set up environment
echo "OPENROUTER_API_KEY=your_key_here" > .env
```

### Run Command Line Interface

```bash
uv run main.py
```

### Launch Web Interface

```bash
./run_app.sh
# Opens at http://localhost:8501
```

### Run Tests

```bash
uv run test.py
# Expected: 19-20/20 tests passed (95-100%)
```

---

## Features

### 1. Single Currency Queries

Ask about any of 42 supported currencies:

- **Current rates**: "What's the latest EUR rate?"
- **Historical**: "What was JPY on March 15, 2023?"
- **Relative time**: "GBP rate yesterday / last week"
- **Trends**: "How has INR changed over the past year?"
- **Averages**: "Average CAD rate last 3 months"

### 2. Cross-Currency Analysis

Calculate exchange rates between any currency pair:

- **Current rates**: "What's the EUR/GBP rate today?"
- **Optimal times**: "When did 1 HKD buy the most JPY?"
- **Historical**: "EUR/GBP on January 1, 2024?"
- **Trends**: "CNY/INR trend past 6 months"

**Cross-Currency Formula:**

```
For "I have A, want B" → Maximize B_rate / A_rate

Example: HKD → JPY
JPY_rate / HKD_rate = 154.6 / 7.8 = 19.82 JPY per HKD
```

### 3. Highest & Lowest Rate Queries

- **All-time extremes**: "Highest AUD rate ever recorded?"
- **Period-specific**: "Lowest EUR rate in 2024?"
- **Recent periods**: "Peak BRL rate in last 6 months?"
- **Comparisons**: "Compare lowest JPY and KRW in 2024"

### 4. Intelligent Time Handling

Agent automatically calculates dates - never asks the user:

- ✅ "yesterday" → Calculates date automatically
- ✅ "last week" → 7 days ago
- ✅ "2 weeks ago" → 14 days back
- ✅ "past 6 months" → Date range calculation

### 5. Smart Error Handling

- Currency typo correction (HKG→HKD, YEN→JPY)
- Fallback to most recent data if exact date unavailable
- Professional explanations with context
- Never returns "no data" without alternatives

---

## Technical Stack

### Core Technologies

- **Language**: Python 3.12+
- **AI Framework**: PydanticAI v1.19.0+
- **Database**: DuckDB (queries Parquet files)
- **LLM Model**: GPT-4o-mini via OpenRouter
- **Web UI**: Streamlit v1.51.0+
- **Package Manager**: uv (required by project)

### Dependencies

```toml
[project]
dependencies = [
    "duckdb>=1.4.2",
    "pydantic-ai-slim[logfire,openai]>=1.19.0",
    "python-dotenv>=1.2.1",
    "streamlit>=1.51.0",
    "rich>=14.2.0",
]
```

### Agent Architecture

```python
# 4 AI Tools:
1. get_current_date()          # Auto-calculate dates
2. validate_currency_code()    # Correct typos
3. query_exchange_rate()       # Execute SQL
4. get_available_currencies()  # List all pairs

# Model Configuration:
model = 'openrouter:openai/gpt-4o-mini'
```

---

## Usage Examples

### Command Line

```python
# Run the agent
uv run main.py

# Example queries:
> What's the latest EUR rate?
> JPY rate yesterday?
> Highest GBP in 2024?
> When did 1 HKD buy most JPY?
> EUR/GBP on January 1, 2024?
```

### Programmatic

```python
from main import agent

# Single query
result = agent.run_sync("What's the EUR rate yesterday?")
print(result.output)

# Multiple queries
queries = [
    "Latest EUR rate?",
    "Highest JPY in 2024?",
    "Current HKD/JPY rate?"
]

for q in queries:
    result = agent.run_sync(q)
    print(f"Q: {q}\nA: {result.output}\n")
```

---

## Web Interface

### Features

- 🎨 **ChatGPT-style dark theme**
- 💬 **Real-time chat with timestamps**
- 📊 **Sidebar with example queries** (clickable)
- 📈 **Session statistics**
- 🧹 **Clear chat button**
- 📱 **Mobile responsive**
- ⚡ **Auto-scrolling messages**

### Launch

```bash
# Method 1: Using launch script
./run_app.sh

# Method 2: Direct command
uv run streamlit run app.py

# Method 3: Custom port
uv run streamlit run app.py --server.port 8080
```

Access at: **http://localhost:8501**

### Web Interface Screenshots

The interface includes:

- **Top Header**: Sticky "Exchange Rate Agent" title
- **Chat Area**: Scrollable message history
- **Input Box**: Fixed at bottom for easy access
- **Sidebar**: Examples, stats, and documentation

---

## Testing

### Run Test Suite

```bash
# Run comprehensive tests (20 scenarios)
uv run test.py
```

### Test Coverage

The test suite covers:

| Category        | Tests | Coverage                           |
| --------------- | ----- | ---------------------------------- |
| Single Currency | 7     | Current, historical, relative time |
| Highest Rates   | 4     | All-time, yearly, recent periods   |
| Lowest Rates    | 4     | All-time, date ranges, comparisons |
| Cross-Currency  | 5     | Current, optimal times, trends     |

### Expected Results

- **Success Rate**: 95-100% (19-20 out of 20 tests)
- **Features Tested**:
  - ✓ Auto date calculation
  - ✓ Currency validation
  - ✓ Cross-currency formulas
  - ✓ SQL query generation
  - ✓ Error handling
  - ✓ Professional responses

---

## Project Structure

```
sql_agent/
├── main.py                 # ⭐ Main agent code (171 lines)
├── app.py                  # Streamlit web interface
├── test.py                 # Comprehensive test suite
├── exchange_rate.parquet   # Data file (233K records)
├── pyproject.toml          # Dependencies (uv managed)
├── uv.lock                 # Lock file
├── .env                    # API key (not in git)
├── run_app.sh             # Web interface launcher
└── README.md              # This file
```

### Key Files

- **`main.py`**: Production agent (171 lines, simplified)
- **`app.py`**: Streamlit web UI with auto-scroll
- **`test.py`**: 20 comprehensive test scenarios
- **`exchange_rate.parquet`**: Historical data (42 currencies)

---

## Data

### Dataset Specifications

- **File**: `exchange_rate.parquet`
- **Currencies**: 42 (against USD)
- **Records**: 233,431 total
- **Date Range**: October 1996 - November 2025
- **Update Frequency**: Daily (when markets are open)

### Database Schema

```sql
Table: exchange_rate.parquet
Columns:
  - symbol (string):      'JPY=X', 'EUR=X', 'GBP=X' (ALWAYS add =X)
  - report_date (string): 'YYYY-MM-DD' format
  - open (string):        Opening rate (use CAST AS DOUBLE)
  - close (string):       Closing rate (use CAST AS DOUBLE)
  - high (string):        Highest rate (use CAST AS DOUBLE)
  - low (string):         Lowest rate (use CAST AS DOUBLE)
```

### Data Format

All rates are in **USD terms**: "1 USD = X foreign currency"

**Example:**

- JPY=X with close=154.6 means: **1 USD = 154.6 JPY**
- HKD=X with close=7.8 means: **1 USD = 7.8 HKD**

### Supported Currencies

42 currencies including: EUR, JPY, GBP, CAD, CHF, AUD, NZD, CNY, HKD, SGD, INR, MXN, BRL, KRW, ZAR, RUB, SEK, NOK, DKK, PLN, THB, IDR, MYR, PHP, CZK, HUF, ILS, CLP, TRY, AED, SAR, and more.

---

## API Reference

### Agent Tools

#### 1. `get_current_date()`

Returns current date for relative time calculations.

```python
# Returns: "Current date: 2025-11-20"
```

#### 2. `validate_currency_code(currency_input: str)`

Validates and corrects currency codes.

```python
validate_currency_code("HKG")  # Returns: "HKD"
validate_currency_code("YEN")  # Returns: "JPY"
```

#### 3. `query_exchange_rate(sql_query: str)`

Executes SQL queries on the exchange rate data.

```python
sql = "SELECT * FROM 'exchange_rate.parquet' WHERE symbol='EUR=X' LIMIT 1"
result = query_exchange_rate(sql)
```

#### 4. `get_available_currencies()`

Returns list of all 42 supported currencies.

```python
# Returns: List of currency codes with descriptions
```

### SQL Query Examples

#### Latest Rate

```sql
SELECT symbol, report_date, CAST(close AS DOUBLE) as rate
FROM 'exchange_rate.parquet'
WHERE symbol='JPY=X'
ORDER BY report_date DESC
LIMIT 1
```

#### Highest Ever

```sql
SELECT report_date, CAST(high AS DOUBLE) as rate
FROM 'exchange_rate.parquet'
WHERE symbol='EUR=X'
ORDER BY CAST(high AS DOUBLE) DESC
LIMIT 1
```

#### Cross-Currency Rate

```sql
-- HKD/JPY rate (how many JPY per HKD)
SELECT h.report_date,
       CAST(j.close AS DOUBLE) / CAST(h.close AS DOUBLE) as jpy_per_hkd
FROM 'exchange_rate.parquet' h
JOIN 'exchange_rate.parquet' j ON h.report_date = j.report_date
WHERE h.symbol='HKD=X' AND j.symbol='JPY=X'
ORDER BY h.report_date DESC
LIMIT 1
```

---

## Troubleshooting

### Common Issues

#### 1. API Errors

```bash
# Check .env file
cat .env
# Should show: OPENROUTER_API_KEY=...
```

#### 2. Import Errors

```bash
# Reinstall dependencies
uv sync
```

#### 3. Data Not Found

- The dataset may not have today's data (market delays)
- Agent automatically falls back to most recent available
- Check data range: October 1996 - November 2025

#### 4. Wrong Results

```bash
# Verify using correct main.py
head -5 main.py
# Should show clean version
```

#### 5. Web Interface Not Loading

```bash
# Check if port is available
lsof -i :8501

# Try different port
uv run streamlit run app.py --server.port 8080
```

---

## Configuration

### Environment Variables

Create a `.env` file:

```bash
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

### Model Configuration

Default model: `openrouter:openai/gpt-4o-mini`

To change model, edit `main.py`:

```python
agent = Agent(
    model='openrouter:openai/gpt-4o-mini',  # Change here
    system_prompt=SYSTEM_PROMPT,
    retries=2,
)
```

---

## Performance

### Metrics

| Metric                   | Value                |
| ------------------------ | -------------------- |
| **Test Success Rate**    | 95-100%              |
| **Supported Currencies** | 42                   |
| **Currency Pairs**       | 1,722                |
| **Date Range**           | 1996-2025 (29 years) |
| **Total Records**        | 233,431              |
| **Code Size**            | 171 lines            |
| **Response Time**        | 2-5 seconds avg      |

---

## Development

### Package Management

This project uses **uv** for dependency management (required by workspace rules).

```bash
# Add dependency
uv add package-name

# Remove dependency
uv remove package-name

# Sync dependencies
uv sync

# Run script
uv run script.py
```

### Code Structure

- **main.py**: Clean, simplified version (171 lines)
- **System prompt**: 58 lines (68% reduction from original)
- **4 tools**: Focused, essential functionality
- **Test coverage**: 20 comprehensive scenarios

---

## License

This project is for educational and analytical purposes.

---

## Support

For issues or questions:

1. Check [Troubleshooting](#troubleshooting) section
2. Review test suite: `uv run test.py`
3. Check data availability in `exchange_rate.parquet`

---

## Version History

### Version 2.0 (Current)

- ✅ Code simplified by 54% (375→171 lines)
- ✅ System prompt reduced 68% (182→58 lines)
- ✅ Added sticky header to web interface
- ✅ Native auto-scrolling in Streamlit
- ✅ Improved test suite

### Version 1.0

- Initial release with full functionality
- 42 currencies, cross-currency support
- Web interface
- Comprehensive testing

---

**Built with ❤️ using PydanticAI, DuckDB, and Streamlit**

**Ready for production use!** ✅
