def generate_signal(df):
    latest = df.iloc[-1]

    score = 0

    # RSI logic
    if latest["RSI"] < 30:
        score += 1
    elif latest["RSI"] > 70:
        score -= 1

    # MACD logic
    if latest["MACD"] > latest["MACD_signal"]:
        score += 1
    else:
        score -= 1

    # Final decision
    if score >= 1:
        return "BUY"
    elif score <= -1:
        return "SELL"
    else:
        return "HOLD"