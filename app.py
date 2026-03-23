from flask import Flask, render_template, jsonify
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from data_collection import get_coin_price, get_coin_list, scrape_reddit_sentiment
from sentiment_analysis import analyze_sentiment, get_sentiment_label
from ml_models import predict_trend
from ai_engine import get_ai_insight

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/trends')
def trends():
    coins = get_coin_list()
    results = []
    for coin in coins:
        price, change = get_coin_price(coin)
        reddit_titles = scrape_reddit_sentiment(coin)
        sentiment_score = analyze_sentiment(reddit_titles)
        sentiment_label = get_sentiment_label(sentiment_score)
        prediction = predict_trend(sentiment_score, change if change else 0)
        ai_insight = get_ai_insight(coin.capitalize(), sentiment_score, change if change else 0)
        
        results.append({
            "name": coin.capitalize(),
            "price": f"${price}" if price else "N/A",
            "change": f"{change}%" if change else "0%",
            "sentiment": sentiment_label,
            "sentiment_score": round(sentiment_score, 2),
            "prediction": prediction,
            "ai_insight": ai_insight
        })
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
