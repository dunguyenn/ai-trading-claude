# Shared Scoring Framework

This file defines the common scoring methodology used across all AI Trading Analyst skills and agents. All analysis dimensions follow this framework.

## Sub-Dimension Scoring (0-20 each)

Every analysis agent scores exactly 5 sub-dimensions, each on a 0-20 scale. The composite score is their sum (0-100).

### Scoring Tiers (per sub-dimension)

| Score | Quality |
|-------|---------|
| 17-20 | Excellent — strong across all criteria |
| 13-16 | Good — favorable with minor caveats |
| 9-12 | Neutral — mixed signals, no clear edge |
| 5-8 | Weak — notable concerns |
| 0-4 | Poor — significant red flags |

## Composite Trade Score (0-100)

The flagship `/trade analyze` command produces a composite score using these weights:

| Category | Weight | Agent |
|----------|--------|-------|
| Technical Strength | 25% | trade-technical |
| Fundamental Quality | 25% | trade-fundamental |
| Sentiment & Momentum | 20% | trade-sentiment |
| Risk Profile | 15% | trade-risk |
| Thesis Conviction | 15% | trade-thesis |

**Formula:** `Composite = (Technical * 0.25) + (Fundamental * 0.25) + (Sentiment * 0.20) + (Risk * 0.15) + (Thesis * 0.15)`

## Trade Grade & Signal Mapping

| Score | Grade | Signal | Description |
|-------|-------|--------|-------------|
| 85-100 | A+ | Strong Buy | High conviction across all dimensions |
| 70-84 | A | Buy | Favorable setup with manageable risks |
| 55-69 | B | Hold/Accumulate | Mixed signals, wait for confirmation |
| 40-54 | C | Neutral/Caution | No clear edge, stay on sidelines |
| 25-39 | D | Caution | Significant headwinds or overvaluation |
| 0-24 | F | Avoid | Major red flags across multiple dimensions |

## Score Color Coding

Used in PDF reports and visual outputs:

| Score Range | Color | Hex |
|-------------|-------|-----|
| 70-100 | Green (Buy) | #00c853 |
| 55-69 | Blue (Hold) | #2196f3 |
| 40-54 | Amber (Caution) | #ff9800 |
| 0-39 | Red (Avoid) | #ff1744 |

## Universal Scoring Rules

These rules apply to ALL scoring across ALL agents and skills:

1. No sub-score can go below 0 or above 20
2. Round the final composite to the nearest integer
3. If data is unavailable for a criterion, do not award or deduct points; note the data gap
4. For pre-revenue or pre-profit companies, score based on trajectory and path to profitability
5. Score each sub-dimension independently before computing the total
6. Every score must be defensible with specific data points

## Agent-Specific Signal Interpretation

Each agent translates its 0-100 composite into an agent-specific signal:

### Technical Agent
| Score | Signal |
|-------|--------|
| 80-100 | Strong Bullish |
| 65-79 | Bullish |
| 50-64 | Neutral |
| 35-49 | Bearish |
| 0-34 | Strong Bearish |

### Fundamental Agent
| Score | Signal |
|-------|--------|
| 80-100 | Exceptional |
| 65-79 | Good |
| 50-64 | Average |
| 35-49 | Below Average |
| 0-34 | Poor |

### Sentiment Agent
| Score | Signal |
|-------|--------|
| 80-100 | Strongly Bullish |
| 65-79 | Bullish |
| 50-64 | Neutral |
| 35-49 | Bearish |
| 0-34 | Strongly Bearish |

### Risk Agent (INVERTED: higher = safer)
| Score | Signal |
|-------|--------|
| 80-100 | Low Risk |
| 65-79 | Moderate Risk |
| 50-64 | Elevated Risk |
| 35-49 | High Risk |
| 0-34 | Extreme Risk |

### Thesis Agent
| Score | Signal |
|-------|--------|
| 80-100 | Strong Conviction |
| 65-79 | Good Setup |
| 50-64 | Watchlist |
| 35-49 | Pass |
| 0-34 | Avoid |
