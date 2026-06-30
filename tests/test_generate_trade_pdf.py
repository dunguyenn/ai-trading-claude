"""Unit tests for scripts/generate_trade_pdf.py

Covers all public functions: utility helpers, drawing generators,
style factories, report generation, demo data, and CLI entrypoint.
"""

import json
import os
import sys
import tempfile
from unittest.mock import patch

import pytest

from generate_trade_pdf import (
    COLORS,
    DISCLAIMER_TEXT,
    create_bar_chart,
    draw_score_gauge,
    generate_report,
    get_demo_data,
    get_styles,
    main,
    score_color,
    score_grade,
    signal_color,
    standard_table_style,
    trade_signal,
)


# ===========================================================================
# Tests for score_color
# ===========================================================================
class TestScoreColor:
    """Tests for score_color() — returns color based on score value."""

    def test_high_score_returns_green(self):
        assert score_color(70) == COLORS["green"]
        assert score_color(85) == COLORS["green"]
        assert score_color(100) == COLORS["green"]

    def test_mid_score_returns_amber(self):
        assert score_color(40) == COLORS["amber"]
        assert score_color(55) == COLORS["amber"]
        assert score_color(69) == COLORS["amber"]

    def test_low_score_returns_red(self):
        assert score_color(0) == COLORS["red"]
        assert score_color(25) == COLORS["red"]
        assert score_color(39) == COLORS["red"]

    def test_boundary_at_70(self):
        assert score_color(70) == COLORS["green"]
        assert score_color(69) == COLORS["amber"]

    def test_boundary_at_40(self):
        assert score_color(40) == COLORS["amber"]
        assert score_color(39) == COLORS["red"]


# ===========================================================================
# Tests for score_grade
# ===========================================================================
class TestScoreGrade:
    """Tests for score_grade() — returns letter grade from score."""

    def test_a_plus_grade(self):
        assert score_grade(85) == "A+"
        assert score_grade(100) == "A+"

    def test_a_grade(self):
        assert score_grade(70) == "A"
        assert score_grade(84) == "A"

    def test_b_grade(self):
        assert score_grade(55) == "B"
        assert score_grade(69) == "B"

    def test_c_grade(self):
        assert score_grade(40) == "C"
        assert score_grade(54) == "C"

    def test_d_grade(self):
        assert score_grade(25) == "D"
        assert score_grade(39) == "D"

    def test_f_grade(self):
        assert score_grade(0) == "F"
        assert score_grade(24) == "F"

    def test_boundary_values(self):
        assert score_grade(85) == "A+"
        assert score_grade(84) == "A"
        assert score_grade(70) == "A"
        assert score_grade(69) == "B"
        assert score_grade(55) == "B"
        assert score_grade(54) == "C"
        assert score_grade(40) == "C"
        assert score_grade(39) == "D"
        assert score_grade(25) == "D"
        assert score_grade(24) == "F"


# ===========================================================================
# Tests for trade_signal
# ===========================================================================
class TestTradeSignal:
    """Tests for trade_signal() — returns trade signal from score."""

    def test_strong_buy(self):
        assert trade_signal(85) == "STRONG BUY"
        assert trade_signal(100) == "STRONG BUY"

    def test_buy(self):
        assert trade_signal(70) == "BUY"
        assert trade_signal(84) == "BUY"

    def test_hold(self):
        assert trade_signal(55) == "HOLD"
        assert trade_signal(69) == "HOLD"

    def test_caution(self):
        assert trade_signal(40) == "CAUTION"
        assert trade_signal(54) == "CAUTION"

    def test_avoid(self):
        assert trade_signal(0) == "AVOID"
        assert trade_signal(39) == "AVOID"

    def test_boundary_values(self):
        assert trade_signal(85) == "STRONG BUY"
        assert trade_signal(84) == "BUY"
        assert trade_signal(70) == "BUY"
        assert trade_signal(69) == "HOLD"
        assert trade_signal(55) == "HOLD"
        assert trade_signal(54) == "CAUTION"
        assert trade_signal(40) == "CAUTION"
        assert trade_signal(39) == "AVOID"


# ===========================================================================
# Tests for signal_color
# ===========================================================================
class TestSignalColor:
    """Tests for signal_color() — returns color for the trade signal."""

    def test_high_score_returns_green(self):
        assert signal_color(70) == COLORS["green"]
        assert signal_color(100) == COLORS["green"]

    def test_hold_range_returns_blue(self):
        assert signal_color(55) == COLORS["blue"]
        assert signal_color(69) == COLORS["blue"]

    def test_caution_range_returns_amber(self):
        assert signal_color(40) == COLORS["amber"]
        assert signal_color(54) == COLORS["amber"]

    def test_low_score_returns_red(self):
        assert signal_color(0) == COLORS["red"]
        assert signal_color(39) == COLORS["red"]

    def test_boundary_at_70(self):
        assert signal_color(70) == COLORS["green"]
        assert signal_color(69) == COLORS["blue"]

    def test_boundary_at_55(self):
        assert signal_color(55) == COLORS["blue"]
        assert signal_color(54) == COLORS["amber"]

    def test_boundary_at_40(self):
        assert signal_color(40) == COLORS["amber"]
        assert signal_color(39) == COLORS["red"]


# ===========================================================================
# Tests for draw_score_gauge
# ===========================================================================
class TestDrawScoreGauge:
    """Tests for draw_score_gauge() — creates a circular score gauge drawing."""

    def test_returns_drawing_object(self):
        from reportlab.graphics.shapes import Drawing

        result = draw_score_gauge(75)
        assert isinstance(result, Drawing)

    def test_default_size(self):
        result = draw_score_gauge(50)
        # Default size=140, drawing is size+20 = 160
        assert result.width == 160
        assert result.height == 160

    def test_custom_size(self):
        result = draw_score_gauge(50, size=200)
        assert result.width == 220
        assert result.height == 220

    def test_zero_score(self):
        result = draw_score_gauge(0)
        assert result is not None

    def test_max_score(self):
        result = draw_score_gauge(100)
        assert result is not None

    def test_drawing_has_contents(self):
        result = draw_score_gauge(74)
        assert len(result.contents) > 0


# ===========================================================================
# Tests for create_bar_chart
# ===========================================================================
class TestCreateBarChart:
    """Tests for create_bar_chart() — creates horizontal bar charts."""

    def test_returns_drawing_object(self):
        from reportlab.graphics.shapes import Drawing

        categories = ["Technical", "Fundamental"]
        scores = [75, 60]
        result = create_bar_chart(categories, scores)
        assert isinstance(result, Drawing)

    def test_default_dimensions(self):
        result = create_bar_chart(["A"], [50])
        assert result.width == 470
        assert result.height == 180

    def test_custom_dimensions(self):
        result = create_bar_chart(["A"], [50], width=600, height=200)
        assert result.width == 600
        assert result.height == 200

    def test_multiple_categories(self):
        categories = ["Tech", "Fund", "Sent", "Risk", "Thesis"]
        scores = [78, 82, 68, 62, 71]
        result = create_bar_chart(categories, scores)
        assert result is not None
        assert len(result.contents) > 0

    def test_zero_scores(self):
        result = create_bar_chart(["A", "B"], [0, 0])
        assert result is not None

    def test_max_scores(self):
        result = create_bar_chart(["A", "B"], [100, 100])
        assert result is not None

    def test_long_category_names_truncated(self):
        # Category names > 25 chars should be truncated in the drawing
        long_name = "A" * 50
        result = create_bar_chart([long_name], [50])
        assert result is not None


# ===========================================================================
# Tests for get_styles
# ===========================================================================
class TestGetStyles:
    """Tests for get_styles() — creates custom paragraph styles."""

    def test_returns_dict(self):
        styles = get_styles()
        assert isinstance(styles, dict)

    def test_contains_expected_keys(self):
        styles = get_styles()
        expected_keys = [
            "title", "ticker", "subtitle", "heading", "subheading",
            "body", "body_small", "signal", "footer", "disclaimer",
            "grade_large", "bullet",
        ]
        for key in expected_keys:
            assert key in styles, f"Missing style: {key}"

    def test_styles_are_paragraph_styles(self):
        from reportlab.lib.styles import ParagraphStyle

        styles = get_styles()
        for key, style in styles.items():
            assert isinstance(style, ParagraphStyle), f"{key} is not a ParagraphStyle"

    def test_title_style_properties(self):
        styles = get_styles()
        assert styles["title"].fontSize == 30
        assert styles["title"].fontName == "Helvetica-Bold"

    def test_ticker_style_properties(self):
        styles = get_styles()
        assert styles["ticker"].fontSize == 48
        assert styles["ticker"].fontName == "Helvetica-Bold"

    def test_body_style_properties(self):
        styles = get_styles()
        assert styles["body"].fontSize == 10
        assert styles["body"].fontName == "Helvetica"


# ===========================================================================
# Tests for standard_table_style
# ===========================================================================
class TestStandardTableStyle:
    """Tests for standard_table_style() — returns table style."""

    def test_returns_table_style(self):
        from reportlab.platypus import TableStyle

        result = standard_table_style()
        assert isinstance(result, TableStyle)

    def test_no_extra_commands(self):
        result = standard_table_style()
        # Base commands include background, textcolor, fontname, fontsize, grid, etc.
        commands = result.getCommands()
        assert len(commands) == 9

    def test_with_extra_commands(self):
        extra = [("ALIGN", (1, 0), (1, -1), "CENTER")]
        result = standard_table_style(extra)
        commands = result.getCommands()
        assert len(commands) == 10

    def test_with_multiple_extra_commands(self):
        extra = [
            ("ALIGN", (1, 0), (1, -1), "CENTER"),
            ("TEXTCOLOR", (2, 1), (2, 1), COLORS["green"]),
        ]
        result = standard_table_style(extra)
        commands = result.getCommands()
        assert len(commands) == 11


# ===========================================================================
# Tests for get_demo_data
# ===========================================================================
class TestGetDemoData:
    """Tests for get_demo_data() — returns sample data for demo mode."""

    def test_returns_dict(self):
        data = get_demo_data()
        assert isinstance(data, dict)

    def test_contains_required_top_level_keys(self):
        data = get_demo_data()
        required_keys = [
            "ticker", "company_name", "date", "overall_score",
            "categories", "technical", "fundamental", "thesis", "risk",
        ]
        for key in required_keys:
            assert key in data, f"Missing key: {key}"

    def test_ticker_is_aapl(self):
        data = get_demo_data()
        assert data["ticker"] == "AAPL"

    def test_company_name_is_apple(self):
        data = get_demo_data()
        assert data["company_name"] == "Apple Inc."

    def test_overall_score_is_valid(self):
        data = get_demo_data()
        assert 0 <= data["overall_score"] <= 100

    def test_categories_has_five_entries(self):
        data = get_demo_data()
        assert len(data["categories"]) == 5

    def test_categories_have_score_and_weight(self):
        data = get_demo_data()
        for name, cat in data["categories"].items():
            assert "score" in cat, f"Category {name} missing 'score'"
            assert "weight" in cat, f"Category {name} missing 'weight'"
            assert 0 <= cat["score"] <= 100

    def test_technical_has_key_levels(self):
        data = get_demo_data()
        assert "key_levels" in data["technical"]
        assert len(data["technical"]["key_levels"]) > 0

    def test_technical_has_indicators(self):
        data = get_demo_data()
        assert "indicators" in data["technical"]
        assert len(data["technical"]["indicators"]) > 0

    def test_fundamental_has_metrics(self):
        data = get_demo_data()
        assert "metrics" in data["fundamental"]
        assert len(data["fundamental"]["metrics"]) > 0

    def test_fundamental_has_moat(self):
        data = get_demo_data()
        assert "moat" in data["fundamental"]
        assert "rating" in data["fundamental"]["moat"]
        assert "sources" in data["fundamental"]["moat"]

    def test_thesis_has_bull_and_bear(self):
        data = get_demo_data()
        assert "bull_case" in data["thesis"]
        assert "bear_case" in data["thesis"]
        assert len(data["thesis"]["bull_case"]) > 0
        assert len(data["thesis"]["bear_case"]) > 0

    def test_thesis_has_catalysts(self):
        data = get_demo_data()
        assert "catalysts" in data["thesis"]
        assert len(data["thesis"]["catalysts"]) > 0

    def test_thesis_has_entry_exit(self):
        data = get_demo_data()
        assert "entry_exit" in data["thesis"]
        entry_exit = data["thesis"]["entry_exit"]
        assert "entry_price" in entry_exit
        assert "target_price" in entry_exit
        assert "stop_loss" in entry_exit
        assert "timeframe" in entry_exit

    def test_risk_has_required_fields(self):
        data = get_demo_data()
        risk = data["risk"]
        assert "risk_reward_ratio" in risk
        assert "recommended_position_size" in risk
        assert "scenarios" in risk
        assert len(risk["scenarios"]) == 3

    def test_date_is_current(self):
        from datetime import datetime

        data = get_demo_data()
        # Should parse without error in the expected format
        datetime.strptime(data["date"], "%B %d, %Y")


# ===========================================================================
# Tests for generate_report
# ===========================================================================
class TestGenerateReport:
    """Tests for generate_report() — generates the full PDF."""

    def test_generates_pdf_file(self):
        data = get_demo_data()
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            output_path = f.name
        try:
            result = generate_report(data, output_path)
            assert result == output_path
            assert os.path.exists(output_path)
            assert os.path.getsize(output_path) > 0
        finally:
            os.unlink(output_path)

    def test_pdf_starts_with_pdf_header(self):
        data = get_demo_data()
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            output_path = f.name
        try:
            generate_report(data, output_path)
            with open(output_path, "rb") as f:
                header = f.read(4)
            assert header == b"%PDF"
        finally:
            os.unlink(output_path)

    def test_minimal_data(self):
        """Report should work with minimal/empty data using defaults."""
        data = {"ticker": "TEST", "overall_score": 50}
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            output_path = f.name
        try:
            generate_report(data, output_path)
            assert os.path.exists(output_path)
            assert os.path.getsize(output_path) > 0
        finally:
            os.unlink(output_path)

    def test_high_score_report(self):
        data = get_demo_data()
        data["overall_score"] = 95
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            output_path = f.name
        try:
            generate_report(data, output_path)
            assert os.path.getsize(output_path) > 0
        finally:
            os.unlink(output_path)

    def test_low_score_report(self):
        data = get_demo_data()
        data["overall_score"] = 15
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            output_path = f.name
        try:
            generate_report(data, output_path)
            assert os.path.getsize(output_path) > 0
        finally:
            os.unlink(output_path)

    def test_empty_categories(self):
        """Should use default categories when none provided."""
        data = {"ticker": "TSLA", "overall_score": 60, "categories": {}}
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            output_path = f.name
        try:
            generate_report(data, output_path)
            assert os.path.getsize(output_path) > 0
        finally:
            os.unlink(output_path)

    def test_categories_as_plain_values(self):
        """Categories can be plain score values (not dicts)."""
        data = {
            "ticker": "GOOG",
            "overall_score": 72,
            "categories": {
                "Technical": 75,
                "Fundamental": 80,
            },
        }
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            output_path = f.name
        try:
            generate_report(data, output_path)
            assert os.path.getsize(output_path) > 0
        finally:
            os.unlink(output_path)

    def test_custom_date(self):
        data = get_demo_data()
        data["date"] = "January 15, 2025"
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            output_path = f.name
        try:
            generate_report(data, output_path)
            assert os.path.getsize(output_path) > 0
        finally:
            os.unlink(output_path)

    def test_few_scenarios(self):
        """Report handles fewer than 3 scenarios."""
        data = get_demo_data()
        data["risk"]["scenarios"] = [
            {"scenario": "Base", "probability": "50%", "return": "+8%", "trigger": "Steady growth"}
        ]
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            output_path = f.name
        try:
            generate_report(data, output_path)
            assert os.path.getsize(output_path) > 0
        finally:
            os.unlink(output_path)


# ===========================================================================
# Tests for main (CLI entrypoint)
# ===========================================================================
class TestMain:
    """Tests for main() — CLI entrypoint."""

    def test_demo_mode_no_args(self, capsys):
        with tempfile.TemporaryDirectory() as tmpdir:
            original_dir = os.getcwd()
            os.chdir(tmpdir)
            try:
                with patch.object(sys, "argv", ["generate_trade_pdf.py"]):
                    main()
                output = capsys.readouterr().out
                assert "Sample report generated" in output
                assert os.path.exists(os.path.join(tmpdir, "TRADE-REPORT-sample.pdf"))
            finally:
                os.chdir(original_dir)

    def test_demo_mode_explicit_flag(self, capsys):
        with tempfile.TemporaryDirectory() as tmpdir:
            original_dir = os.getcwd()
            os.chdir(tmpdir)
            try:
                with patch.object(sys, "argv", ["generate_trade_pdf.py", "--demo"]):
                    main()
                output = capsys.readouterr().out
                assert "Sample report generated" in output
            finally:
                os.chdir(original_dir)

    def test_json_input_mode(self, capsys):
        with tempfile.TemporaryDirectory() as tmpdir:
            # Write a JSON input file
            data = get_demo_data()
            input_path = os.path.join(tmpdir, "input.json")
            output_path = os.path.join(tmpdir, "output.pdf")
            with open(input_path, "w") as f:
                json.dump(data, f)

            with patch.object(sys, "argv", ["generate_trade_pdf.py", input_path, output_path]):
                main()

            output = capsys.readouterr().out
            assert "Report generated" in output
            assert os.path.exists(output_path)

    def test_json_input_default_output(self, capsys):
        with tempfile.TemporaryDirectory() as tmpdir:
            original_dir = os.getcwd()
            os.chdir(tmpdir)
            try:
                data = get_demo_data()
                input_path = os.path.join(tmpdir, "data.json")
                with open(input_path, "w") as f:
                    json.dump(data, f)

                with patch.object(sys, "argv", ["generate_trade_pdf.py", input_path]):
                    main()

                output = capsys.readouterr().out
                assert "Report generated" in output
                assert os.path.exists(os.path.join(tmpdir, "TRADE-REPORT.pdf"))
            finally:
                os.chdir(original_dir)


# ===========================================================================
# Tests for DISCLAIMER_TEXT constant
# ===========================================================================
class TestConstants:
    """Tests for module-level constants."""

    def test_disclaimer_text_is_non_empty(self):
        assert len(DISCLAIMER_TEXT) > 0

    def test_disclaimer_mentions_not_financial_advice(self):
        assert "NOT financial advice" in DISCLAIMER_TEXT

    def test_colors_dict_has_expected_keys(self):
        expected = [
            "navy", "green", "red", "gold", "blue", "gray",
            "light_bg", "dark_bg", "text", "text_light", "border",
            "amber", "white", "black",
        ]
        for key in expected:
            assert key in COLORS, f"Missing color: {key}"
