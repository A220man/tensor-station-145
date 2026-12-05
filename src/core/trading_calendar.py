"""
Trading calendar configurations for global markets.

Follows the pattern established in issues #1718 (JP/KR) and #2591 (Indian NSE).
"""

# Indian trading calendar: XBOM / Asia/Kolkata
# Market "in" configured with XBOM exchange and Asia/Kolkata timezone
INDIAN_TRADING_CALENDAR = {
    "market": "in",
    "exchange": "XBOM",
    "timezone": "Asia/Kolkata",
    "open": "09:15",
    "close": "15:30",
    "description": "National Stock Exchange of India (NSE) / Bombay Stock Exchange (BSE)",
}

# Japanese trading calendar
JAPAN_TRADING_CALENDAR = {
    "market": "jp",
    "exchange": "XTKS",
    "timezone": "Asia/Tokyo",
    "open": "09:00",
    "close": "15:00",
    "description": "Tokyo Stock Exchange",
}

# Korean trading calendar
KOREA_TRADING_CALENDAR = {
    "market": "kr",
    "exchange": "XKRX",
    "timezone": "Asia/Seoul",
    "open": "09:00",
    "close": "15:00",
    "description": "Korea Exchange",
}


def get_indian_calendar() -> dict:
    """Get the Indian trading calendar configuration."""
    return INDIAN_TRADING_CALENDAR


def get_japan_calendar() -> dict:
    """Get the Japanese trading calendar configuration."""
    return JAPAN_TRADING_CALENDAR


def get_korea_calendar() -> dict:
    """Get the Korean trading calendar configuration."""
    return KOREA_TRADING_CALENDAR


def is_market_hours(market: str, time_str: str) -> bool:
    """Check if a given time is within market hours for the specified market."""
    calendars = {
        "in": INDIAN_TRADING_CALENDAR,
        "jp": JAPAN_TRADING_CALENDAR,
        "kr": KOREA_TRADING_CALENDAR,
    }
    calendar = calendars.get(market)
    if not calendar:
        return False
    # Simple comparison: time_str should be in HH:MM format
    # and fall between open and close
    open_time = calendar["open"]
    close_time = calendar["close"]
    return open_time <= time_str <= close_time


def get_market_timezone(market: str) -> str:
    """Get the timezone for a given market."""
    calendars = {
        "in": "Asia/Kolkata",
        "jp": "Asia/Tokyo",
        "kr": "Asia/Seoul",
    }
    return calendars.get(market, "UTC")


# Indian market prompt semantics
INDIAN_MARKET_PROMPT = (
    "Indian equities market (NSE/BSE). "
    "Use .NS suffix for National Stock Exchange, .BO for Bombay Stock Exchange. "
    "Trading hours: 09:15–15:30 IST (Asia/Kolkata). "
    "Key indices: NIFTY 50 (^NSEI), SENSEX (^BSESN)."
)


def get_indian_market_prompt() -> str:
    """Get the prompt semantics for the Indian market."""
    return INDIAN_MARKET_PROMPT
