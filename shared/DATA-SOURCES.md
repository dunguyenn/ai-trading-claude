# Shared Data Sources & WebSearch Patterns

This file defines common WebSearch query templates used across multiple AI Trading Analyst skills and agents. Reference these instead of duplicating search patterns.

## Price & Market Data

```
"[TICKER] stock price today market cap 52 week range"
"[TICKER] stock quote current price volume"
```

## Technical Indicators

```
"[TICKER] stock technical analysis moving averages RSI MACD"
"[TICKER] stock chart support resistance levels"
"[TICKER] stock volume analysis 52 week high low"
"[TICKER] stock relative strength vs S&P 500 SPY"
```

## Fundamental Data

```
"[TICKER] financial statements revenue earnings margins"
"[TICKER] valuation PE ratio forward PE EV EBITDA"
"[TICKER] free cash flow balance sheet debt to equity"
"[TICKER] earnings growth revenue growth estimates"
```

## Competitive & Moat Analysis

```
"[TICKER] competitive moat market share analysis"
"[TICKER] competitors industry comparison"
"[TICKER] competitive positioning market share trends"
```

## Sentiment & Social

```
"[TICKER] stock news latest headlines"
"[TICKER] analyst rating upgrade downgrade price target"
"[TICKER] Reddit WallStreetBets StockTwits social media buzz"
"[TICKER] insider buying selling SEC Form 4 transactions"
"[TICKER] institutional ownership changes 13F"
"[TICKER] short interest float"
```

## Risk Data

```
"[TICKER] stock beta volatility historical drawdown"
"[TICKER] stock average volume liquidity market cap"
"[TICKER] stock implied volatility options put call ratio"
"[TICKER] stock risks regulatory legal proceedings"
"[TICKER] stock correlation SPY sector"
```

## Thesis & Catalyst

```
"[TICKER] investment thesis bull case bear case"
"[TICKER] upcoming catalysts product launch earnings"
"[TICKER] stock debate analyst disagreement"
"[TICKER] stock price target upside downside scenarios"
```

## Options Data

```
"[TICKER] options chain implied volatility"
"[TICKER] stock options expected move earnings"
"[TICKER] put call ratio options flow"
"[TICKER] options unusual activity"
```

## Earnings Data

```
"[TICKER] earnings date [QUARTER] [YEAR]"
"[TICKER] earnings whisper number estimate"
"[TICKER] earnings preview analyst expectations"
"[TICKER] earnings surprise history last 8 quarters"
```

## Sector & Macro

```
"S&P 500 sector performance 1 week 1 month 3 month YTD"
"sector ETF performance comparison XLK XLV XLF XLE XLY XLP XLI"
"sector ETF fund flows inflows outflows [MONTH] [YEAR]"
"economic cycle phase expansion contraction recession indicators"
"Federal Reserve interest rate outlook policy [YEAR]"
```

## Dividend Data

```
"[TICKER] dividend yield payout ratio history"
"[TICKER] dividend growth rate consecutive increases"
"[TICKER] ex dividend date next payment"
```

## Data Freshness Rules

1. Always prefer the most recent data available
2. Note the date/time data was retrieved
3. If data appears stale (>24 hours for prices), mention it explicitly
4. For fundamental data, use TTM (trailing twelve months) unless stated otherwise
5. For estimates, use the consensus as of the query date
