import pandas as pd
import numpy as np

def predict_trend(sentiment_score, price_change_24h):
    # This is a simple heuristic-based predictive model
    # High sentiment + high price change = Strong Bullish
    # Low sentiment + low price change = Strong Bearish
    # Mixed results = Neutral/Volatile

    prediction_score = (sentiment_score * 0.7) + (price_change_24h / 100 * 0.3)
    
    if prediction_score > 0.3:
        return "Mooning (Strong Buy)"
    elif prediction_score > 0.05:
        return "Steady Uptrend"
    elif prediction_score < -0.3:
        return "Crashing (Avoid)"
    elif prediction_score < -0.05:
        return "Downtrend"
    else:
        return "Ranging / Sideways"

if __name__ == "__main__":
    print(f"Prediction (0.4 sentiment, 5% change): {predict_trend(0.4, 5)}")
    print(f"Prediction (-0.6 sentiment, -10% change): {predict_trend(-0.6, -10)}")
