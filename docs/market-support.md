# Market Support Documentation

## Indian NSE Market Support (Issue #2591)

### Overview
Indian equities support via yfinance `.NS` suffix codes, following the JP/KR market support pattern from issue #1718.

### Market Recognition
- `.NS` suffix → National Stock Exchange of India (NSE)
- `.BO` suffix → Bombay Stock Exchange (BSE)

### Symbol Recognition Functions
- `is_indian_symbol(symbol)` → True if symbol ends with `.NS` or `.BO`
- `strip_indian_suffix(symbol)` → Strip `.NS` or `.BO` from symbol
- `get_exchange_code(symbol)` → Returns `"NSE"` or `"BSE"` based on suffix
- `get_market_from_symbol(symbol)` → Returns `"in"` for Indian symbols

### Index Mappings
| Index Symbol | Name | Exchange | Market |
|---|---|---|---|
| `^NSEI` | NIFTY 50 | NSE | `in` |
| `^BSESN` | SENSEX | BSE | `in` |

### Trading Calendar
- **Market**: `in`
- **Exchange**: `XBOM`
- **Timezone**: `Asia/Kolkata`
- **Hours**: 09:15–15:30 IST
- **Key indices**: NIFTY 50 (`^NSEI`), SENSEX (`^BSESN`)

### Prompt Semantics
```
Indian equities market (NSE/BSE). 
Use .NS suffix for National Stock Exchange, .BO for Bombay Stock Exchange. 
Trading hours: 09:15–15:30 IST (Asia/Kolkata). 
Key indices: NIFTY 50 (^NSEI), SENSEX (^BSESN).
```

### Integration Points
- Market symbol utilities: `src/services/market_symbol_utils.py`
- Trading calendar: `src/core/trading_calendar.py`
- Tests: `tests/test_yfinance_indian_indices.py`
