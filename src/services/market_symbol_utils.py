"""
Market symbol utilities for recognizing exchange suffixes and mapping to
exchange codes and trading calendars.

Follows the pattern established in issues #1718 (JP/KR) and #2591 (Indian NSE).
"""

# Indian NSE suffix recognition
# .NS = National Stock Exchange of India
INDIAN_NSE_SUFFIX = ".NS"

# Indian BSE suffix recognition
# .BO = Bombay Stock Exchange
INDIAN_BSE_SUFFIX = ".BO"

# Market name mappings
MARKET_NAMES = {
    # Indian markets
    "in": "India",
    # Japanese markets
    "jp": "Japan",
    # Korean markets
    "kr": "Korea",
}

# Exchange code mappings
EXCHANGE_CODES = {
    # Indian exchanges
    "NSE": "NSE",
    "BSE": "BSE",
    # Japanese exchanges
    "TSE": "TSE",
    "NSE_J": "NSE",  # Japan NSE (different from India)
    # Korean exchanges
    "KSE": "KSE",
}

# Trading calendar configurations
TRADING_CALENDARS = {
    # Indian market: XBOM / Asia/Kolkata
    "in": {
        "exchange": "XBOM",
        "timezone": "Asia/Kolkata",
        "suffixes": [INDIAN_NSE_SUFFIX, INDIAN_BSE_SUFFIX],
    },
    # Japanese market
    "jp": {
        "exchange": "XTKS",
        "timezone": "Asia/Tokyo",
        "suffixes": [".T", ".K"],
    },
    # Korean market
    "kr": {
        "exchange": "XKRX",
        "timezone": "Asia/Seoul",
        "suffixes": [".KQ", ".KS"],
    },
}


def is_indian_symbol(symbol: str) -> bool:
    """Check if a symbol is an Indian equity (NSE or BSE)."""
    return symbol.endswith(INDIAN_NSE_SUFFIX) or symbol.endswith(INDIAN_BSE_SUFFIX)


def strip_indian_suffix(symbol: str) -> str:
    """Strip the .NS or .BO suffix from an Indian symbol."""
    if symbol.endswith(INDIAN_NSE_SUFFIX):
        return symbol[:-len(INDIAN_NSE_SUFFIX)]
    if symbol.endswith(INDIAN_BSE_SUFFIX):
        return symbol[:-len(INDIAN_BSE_SUFFIX)]
    return symbol


def get_exchange_code(symbol: str) -> str:
    """Get the exchange code for a symbol based on suffix."""
    if symbol.endswith(INDIAN_NSE_SUFFIX):
        return EXCHANGE_CODES["NSE"]
    if symbol.endswith(INDIAN_BSE_SUFFIX):
        return EXCHANGE_CODES["BSE"]
    return "UNKNOWN"


def get_market_from_symbol(symbol: str) -> str:
    """Determine the market identifier from a symbol suffix."""
    if is_indian_symbol(symbol):
        return "in"
    return "unknown"


def get_index_mapping(index_name: str) -> dict:
    """Get index mapping for known indices."""
    index_map = {
        "^NSEI": {
            "name": "NIFTY 50",
            "exchange": "NSE",
            "market": "in",
        },
        "^BSESN": {
            "name": "SENSEX",
            "exchange": "BSE",
            "market": "in",
        },
    }
    return index_map.get(index_name, {})


def get_trading_calendar(market: str) -> dict:
    """Get trading calendar configuration for a market."""
    return TRADING_CALENDARS.get(market, {})


# Prompt semantics for Indian market
INDIAN_MARKET_PROMPT = (
    "Indian equities market (NSE/BSE). "
    "Use .NS suffix for National Stock Exchange, .BO for Bombay Stock Exchange. "
    "Trading hours: 09:15–15:30 IST (Asia/Kolkata). "
    "Key indices: NIFTY 50 (^NSEI), SENSEX (^BSESN)."
)

# NIFTY 50 and SENSEX index symbols
NIFTY_50_SYMBOL = "^NSEI"
SENSEX_SYMBOL = "^BSESN"


