"""Shared fixtures for AI Trading Claude tests."""

import sys
import os

# Add the scripts directory to the path so we can import generate_trade_pdf
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
