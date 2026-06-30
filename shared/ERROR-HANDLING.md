# Shared Error Handling Patterns

This file defines common error handling patterns used across all AI Trading Analyst skills and agents.

## Ticker Validation Errors

| Error | Response |
|-------|----------|
| Ticker not found | "Could not find data for [TICKER]. Please verify the ticker symbol." |
| Ticker delisted | "[TICKER] appears to be delisted or no longer actively traded." |
| Ambiguous ticker | "Multiple matches found for [TICKER]. Did you mean: [options]?" |

## Data Retrieval Errors

| Error | Response |
|-------|----------|
| No price data | "Unable to retrieve current price data for [TICKER]. The market may be closed or data temporarily unavailable." |
| Stale data | "Price data for [TICKER] may be delayed. Last available: $X on [DATE]." |
| Partial data | "Some data for [TICKER] is unavailable. Analysis may be incomplete. Proceeding with available data." |
| WebSearch failure | Retry with a modified query. If still failing, note: "Unable to gather [specific data]. This section is based on limited information." |

## Analysis-Specific Errors

| Error | Response |
|-------|----------|
| Limited history | "[TICKER] has only X quarters of earnings/trading history. Analysis may be less reliable." |
| ETF detected | "[TICKER] is an ETF, not an individual stock. Adjusting analysis to focus on holdings, sector exposure, and fund-specific metrics." |
| No options data | "Could not find options pricing data for [TICKER]. Expected move calculation is not available." |
| No insider data | "No significant insider transactions found for [TICKER] in the last 90 days." |
| No analyst coverage | "[TICKER] has limited or no analyst coverage. Sentiment scoring will be based on available data." |

## File/System Errors

| Error | Response |
|-------|----------|
| Output file exists | Overwrite with new analysis, noting: "Previous analysis found. Generating updated report." |
| No input files | "No analysis files found. Run some analyses first (e.g., `/trade analyze AAPL`) and then try again." |
| Script not found | "[Script] not found. Creating it now..." |
| Dependency missing | "Required dependency [X] not installed. Installing now... If this fails, run: `pip3 install [X]`" |

## Recovery Strategy

For all errors, follow this escalation pattern:

1. **Retry**: Modify the query/approach and try again (up to 2 retries)
2. **Degrade gracefully**: If retries fail, proceed with available data and note the gap
3. **Report**: Clearly communicate what data is missing and how it affects the analysis
4. **Never fabricate**: Never make up data to fill gaps — always disclose missing information
