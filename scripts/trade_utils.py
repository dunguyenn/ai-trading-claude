"""
Shared utility functions for AI Trading Analyst.
Scoring, grading, and signal logic used by PDF generation
and any future report formats.
"""

from trade_config import (
    COLORS,
    GRADE_THRESHOLDS,
    SIGNAL_THRESHOLDS,
    SCORE_COLOR_THRESHOLDS,
    SIGNAL_COLOR_THRESHOLDS,
    POSITION_SIZING,
)


def _lookup(score, thresholds):
    """Return the value from the first threshold where score >= min_score."""
    for min_score, value in thresholds:
        if score >= min_score:
            return value
    return thresholds[-1][1]


def score_color(score):
    """Return reportlab color based on score value (trading context)."""
    key = _lookup(score, SCORE_COLOR_THRESHOLDS)
    return COLORS[key]


def score_grade(score):
    """Return trade grade (A+, A, B, C, D, F) from score."""
    return _lookup(score, GRADE_THRESHOLDS)


def trade_signal(score):
    """Return trade signal (STRONG BUY, BUY, HOLD, CAUTION, AVOID) from score."""
    return _lookup(score, SIGNAL_THRESHOLDS)


def signal_color(score):
    """Return reportlab color for the trade signal."""
    key = _lookup(score, SIGNAL_COLOR_THRESHOLDS)
    return COLORS[key]


def score_status(score):
    """Return a qualitative status label for a score."""
    if score >= 70:
        return "Strong"
    elif score >= 40:
        return "Mixed"
    return "Weak"


def position_size_recommendation(risk_score):
    """Return (max_pct, description) for position sizing based on risk score."""
    for min_score, max_pct, desc in POSITION_SIZING:
        if risk_score >= min_score:
            return max_pct, desc
    return POSITION_SIZING[-1][1], POSITION_SIZING[-1][2]
