# Shared Output Template

This file defines the common output structure and formatting conventions used across all TRADE-*.md analysis files.

## Standard Output Header

Every TRADE-*.md output file should begin with:

```markdown
# [Analysis Type]: [TICKER] — [Company Name]

**Generated:** [DATE] | **Current Price:** $[PRICE] | **Market Cap:** $[CAP]

> **DISCLAIMER:** For educational/research purposes only. Not financial advice.

---
```

## Standard Score Summary Table

All agents that produce scores should include this summary table format:

```markdown
## Score Summary

| Dimension | Score | Max | Assessment |
|-----------|-------|-----|------------|
| [Dimension 1] | X | 20 | [brief assessment] |
| [Dimension 2] | X | 20 | [brief assessment] |
| [Dimension 3] | X | 20 | [brief assessment] |
| [Dimension 4] | X | 20 | [brief assessment] |
| [Dimension 5] | X | 20 | [brief assessment] |
| **Total** | **X** | **100** | **[Overall Signal]** |
```

## Standard Key Observations Section

```markdown
## Key Observations
1. [Most important finding — supported by specific data]
2. [Second most important finding]
3. [Third finding]
4. [Fourth finding, if relevant]
```

## Standard Bull/Bear Format

```markdown
## Strengths
- [Strength 1 with supporting metric]
- [Strength 2]
- [Strength 3]

## Weaknesses / Risks
- [Risk 1 with specific data point]
- [Risk 2]
- [Risk 3]
```

## Standard Output Footer

Every TRADE-*.md output file should end with:

```markdown
---

*DISCLAIMER: For educational/research purposes only. Not financial advice.
Always consult a licensed financial advisor before making investment decisions.*
```

## Standard JSON Output Format (for agent subagent responses)

All agents should return JSON in this structure when invoked by the orchestrator:

```json
{
  "agent": "[agent-name]",
  "ticker": "[TICKER]",
  "analysis_date": "[YYYY-MM-DD]",
  "[dimension]_score": 0,
  "sub_scores": {
    "[sub_dimension_1]": {"score": 0, "max": 20, "assessment": ""},
    "[sub_dimension_2]": {"score": 0, "max": 20, "assessment": ""},
    "[sub_dimension_3]": {"score": 0, "max": 20, "assessment": ""},
    "[sub_dimension_4]": {"score": 0, "max": 20, "assessment": ""},
    "[sub_dimension_5]": {"score": 0, "max": 20, "assessment": ""}
  },
  "signal": "",
  "key_observations": [],
  "disclaimer": "For educational/research purposes only. Not financial advice."
}
```

## File Naming Convention

| Analysis Type | File Name Pattern |
|---------------|-------------------|
| Full Analysis | `TRADE-ANALYSIS-[TICKER].md` |
| Technical | `TRADE-TECHNICAL-[TICKER].md` |
| Fundamental | `TRADE-FUNDAMENTAL-[TICKER].md` |
| Sentiment | `TRADE-SENTIMENT-[TICKER].md` |
| Risk | `TRADE-RISK-[TICKER].md` |
| Thesis | `TRADE-THESIS-[TICKER].md` |
| Comparison | `TRADE-COMPARE-[T1]-vs-[T2].md` |
| Options | `TRADE-OPTIONS-[TICKER].md` |
| Portfolio | `TRADE-PORTFOLIO.md` |
| Earnings | `TRADE-EARNINGS-[TICKER].md` |
| Screen | `TRADE-SCREEN-[CRITERIA].md` |
| Sector | `TRADE-SECTOR-[SECTOR].md` |
| Watchlist | `TRADE-WATCHLIST.md` |
| PDF Report | `TRADE-REPORT.pdf` |
