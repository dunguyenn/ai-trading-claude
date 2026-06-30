# Shared Input Handling Pattern

This file defines the dual-mode invocation pattern used by all analysis agents. Reference this instead of duplicating input handling logic.

## Dual-Mode Invocation

All analysis agents accept two types of input:

### Mode 1: Direct User Invocation

When the user runs `/trade <agent> <TICKER>` directly:
1. Accept the ticker symbol
2. Gather ALL required data yourself via WebSearch
3. Score each sub-dimension based on the gathered data
4. Output the complete analysis in the agent's format

### Mode 2: Subagent Invocation via Orchestrator

When the `trade-analyze` orchestrator passes a `DISCOVERY_BRIEF`:
1. Parse the brief for pre-gathered context (price, market cap, sector, recent news)
2. Use the brief as a starting point — do NOT treat it as complete
3. Gather ADDITIONAL data via WebSearch specific to your dimension
4. Score each sub-dimension based on combined data (brief + your research)
5. Output the analysis in JSON format for the orchestrator to consume

### Discovery Brief Structure

When receiving a discovery brief, it typically contains:

```json
{
  "ticker": "AAPL",
  "company_name": "Apple Inc.",
  "current_price": 178.50,
  "market_cap": "$2.8T",
  "sector": "Technology",
  "recent_news_summary": "...",
  "key_metrics": {...}
}
```

### Input Validation

Regardless of invocation mode:
1. Validate the ticker symbol exists and is tradeable
2. If the ticker is an ETF, note this and adjust analysis approach
3. If the ticker is a recently IPO'd company (<4 quarters), flag limited historical data
4. If the ticker is an ADR or foreign listing, note currency/market hours considerations

## Ticker Symbol Handling

- Accept uppercase (AAPL) or lowercase (aapl) — normalize to uppercase
- Handle common variations: BRK.B vs BRK-B, etc.
- If ambiguous, ask the user to clarify or search for the most likely match
