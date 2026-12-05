"""
Tests for Indian NSE market support following the JP/KR test pattern from issue #1718.

Tests Indian equities recognition via .NS suffix, index mappings, and trading calendar.
"""

import pytest

from src.services.market_symbol_utils import (
    is_indian_symbol,
    strip_indian_suffix,
    get_exchange_code,
    get_market_from_symbol,
    get_index_mapping,
)
from src.core.trading_calendar import (
    get_indian_calendar,
    get_indian_market_prompt,
    is_market_hours,
    get_market_timezone,
)


class TestIndianNSESupport:
    """Tests for Indian NSE (.NS) market recognition."""

    def test_is_indian_symbol_nsuffix(self):
        """ .NS suffix should be recognized as Indian."""
        assert is_indian_symbol("RELIANCE.NS") is True
        assert is_indian_symbol("TCS.NS") is True

    def test_is_indian_symbol_bosuffix(self):
        """ .BO suffix should be recognized as Indian."""
        assert is_indian_symbol("RELIANCE.BO") is True
        assert is_indian_symbol("TCS.BO") is True

    def test_is_indian_symbol_non_indian(self):
        """ Non-Indian symbols should not be recognized."""
        assert is_indian_symbol("AAPL") is False
        assert is_indian_symbol("7203.T") is False

    def test_strip_indian_suffix_ns(self):
        """ Strip .NS suffix from symbol."""
        assert strip_indian_suffix("RELIANCE.NS") == "RELIANCE"
        assert strip_indian_suffix("TCS.NS") == "TCS"

    def test_strip_indian_suffix_bo(self):
        """ Strip .BO suffix from symbol."""
        assert strip_indian_suffix("RELIANCE.BO") == "RELIANCE"
        assert strip_indian_suffix("TCS.BO") == "TCS"

    def test_get_exchange_code_ns(self):
        """ .NS should map to NSE exchange code."""
        assert get_exchange_code("RELIANCE.NS") == "NSE"

    def test_get_exchange_code_bo(self):
        """ .BO should map to BSE exchange code."""
        assert get_exchange_code("RELIANCE.BO") == "BSE"

    def test_get_market_from_symbol(self):
        """ Indian symbols should return 'in' market."""
        assert get_market_from_symbol("RELIANCE.NS") == "in"
        assert get_market_from_symbol("RELIANCE.BO") == "in"

    def test_get_market_from_symbol_non_indian(self):
        """ Non-Indian symbols should return 'unknown'."""
        assert get_market_from_symbol("AAPL") == "unknown"
        assert get_market_from_symbol("7203.T") == "unknown"

    def test_get_index_mapping_nifty(self):
        """ ^NSEI should map to NIFTY 50."""
        mapping = get_index_mapping("^NSEI")
        assert mapping["name"] == "NIFTY 50"
        assert mapping["exchange"] == "NSE"
        assert mapping["market"] == "in"

    def test_get_index_mapping_sensex(self):
        """ ^BSESN should map to SENSEX."""
        mapping = get_index_mapping("^BSESN")
        assert mapping["name"] == "SENSEX"
        assert mapping["exchange"] == "BSE"
        assert mapping["market"] == "in"

    def test_get_index_mapping_unknown(self):
        """ Unknown index should return empty dict."""
        mapping = get_index_mapping("^UNKNOWN")
        assert mapping == {}


class TestIndianTradingCalendar:
    """Tests for Indian trading calendar configuration."""

    def test_get_indian_calendar(self):
        """ Indian calendar should have correct config."""
        calendar = get_indian_calendar()
        assert calendar["market"] == "in"
        assert calendar["exchange"] == "XBOM"
        assert calendar["timezone"] == "Asia/Kolkata"
        assert calendar["open"] == "09:15"
        assert calendar["close"] == "15:30"

    def test_indian_market_prompt(self):
        """ Indian market prompt should contain key info."""
        prompt = get_indian_market_prompt()
        assert "Indian equities" in prompt
        assert ".NS" in prompt
        assert ".BO" in prompt
        assert "NIFTY 50" in prompt
        assert "SENSEX" in prompt
        assert "Asia/Kolkata" in prompt

    def test_is_market_hours_indian(self):
        """ Indian market hours check."""
        assert is_market_hours("in", "09:15") is True
        assert is_market_hours("in", "15:30") is True
        assert is_market_hours("in", "12:00") is True
        assert is_market_hours("in", "09:00") is False
        assert is_market_hours("in", "16:00") is False

    def test_get_market_timezone_indian(self):
        """ Indian timezone should be Asia/Kolkata."""
        assert get_market_timezone("in") == "Asia/Kolkata"
        assert get_market_timezone("jp") == "Asia/Tokyo"
        assert get_market_timezone("kr") == "Asia/Seoul"


def test_indian_symbol_recognition():
    """Quick recognition test for Indian symbols."""
    from src.services.market_symbol_utils import get_index_mapping
    
    # Test NSE .NS suffix
    assert is_indian_symbol("INFY.NS") is True
    assert strip_indian_suffix("INFY.NS") == "INFY"
    assert get_exchange_code("INFY.NS") == "NSE"
    assert get_market_from_symbol("INFY.NS") == "in"
    
    # Test BSE .BO suffix
    assert is_indian_symbol("SBIN.BO") is True
    assert strip_indian_suffix("SBIN.BO") == "SBIN"
    assert get_exchange_code("SBIN.BO") == "BSE"
    assert get_market_from_symbol("SBIN.BO") == "in"
    
    # Test index mappings
    nifty = get_index_mapping("^NSEI")
    assert nifty["name"] == "NIFTY 50"
    sensex = get_index_mapping("^BSESN")
    assert sensex["name"] == "SENSEX"
