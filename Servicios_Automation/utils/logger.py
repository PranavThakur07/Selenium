from datetime import datetime


def log_step(message, status="INFO"):
    symbols = {
        "PASS": "✓",
        "FAIL": "✗",
        "INFO": "→",
        "WARN": "⚠"
    }

    symbol = symbols.get(status, "→")
    timestamp = datetime.now().strftime("%H:%M:%S")

    print(f"[{timestamp}] {symbol} {message}")