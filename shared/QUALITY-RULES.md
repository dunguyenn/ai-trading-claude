# Shared Quality Standards & Rules

This file defines common quality standards that apply across ALL AI Trading Analyst skills and agents. Reference these instead of duplicating rules in each skill file.

## Universal Data Rules

1. **ALWAYS** use WebSearch for current market data — never fabricate prices, scores, metrics, or dates
2. **ALWAYS** note the date and time data was retrieved — market data is time-sensitive
3. **ALWAYS** prefer the most recent data available
4. **NEVER** use stale financial data if more recent quarterly results are available
5. **ALWAYS** flag when data may be delayed, approximate, or unavailable

## Universal Analysis Rules

1. **ALWAYS** present both bullish and bearish perspectives — no one-sided analysis
2. **ALWAYS** use probabilistic language — never claim certainty about future outcomes
3. **ALWAYS** include specific numbers and data points to support every assessment
4. **NEVER** let personal opinion influence the assessment — report what the data shows
5. **ALWAYS** score each sub-dimension independently before computing the total
6. **ALWAYS** compare metrics to appropriate benchmarks (sector average, not market-wide)

## Universal Output Rules

1. **ALWAYS** include the disclaimer at the top and bottom of every output file (see `shared/DISCLAIMER.md`)
2. **ALWAYS** include the analysis date in the output
3. **NEVER** recommend specific buy/sell actions without noting they are suggestions, not advice
4. **ALWAYS** round dollar values to 2 decimal places, percentages to 1 decimal place
5. **ALWAYS** use consistent formatting across all output sections

## Universal Edge Cases

### ETFs and Funds
- If the ticker is an ETF, note this and adjust analysis to focus on holdings, sector exposure, expense ratio, and tracking error rather than individual company fundamentals

### Recently IPO'd Companies
- If fewer than 4 quarters of public data exist, flag limited history
- Score conservatively on dimensions with insufficient data
- Note that technical patterns are less reliable with limited price history

### ADRs and Foreign Listings
- Note currency risk
- Note differences in reporting standards
- Note market hours and trading venue considerations

### Pre-Revenue / Pre-Profit Companies
- Adjust scoring to focus on growth rate, cash runway, TAM, and path to profitability
- Do not penalize for current lack of profitability if growth trajectory justifies it
- Flag cash burn rate and months of runway

### Penny Stocks / Micro-Caps (< $300M)
- Flag liquidity risk prominently
- Note potential for wider spreads and slippage
- Reduce position size recommendations

## Data Conflict Resolution

When data from different sources conflicts:
1. Prefer data from primary financial data providers (exchange feeds, SEC filings)
2. Cross-reference with at least 2 sources for critical metrics
3. When in doubt, note the range of values found and use the more conservative estimate
4. Flag the discrepancy in the output
