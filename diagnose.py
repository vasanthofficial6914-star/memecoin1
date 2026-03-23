import sys
import os
import requests

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from data_collection import get_coin_price, scrape_reddit_sentiment
from ai_engine import get_ai_insight
from sentiment_analysis import analyze_sentiment

def diagnose():
    print("--- Diagnostic Report (with timeouts) ---")
    
    # Test CoinGecko
    print("\n1. Testing CoinGecko (get_coin_price):")
    try:
        # We'll monkeypatch requests for a quick timeout test here if needed, 
        # but let's just see if the original function works first.
        price, change = get_coin_price("dogecoin")
        if price is not None:
            print(f"   SUCCESS: Dogecoin Price: {price}, Change: {change}%")
        else:
            print("   FAILURE: Could not fetch CoinGecko data.")
    except Exception as e:
        print(f"   ERROR: {e}")

    # Test Reddit
    print("\n2. Testing Reddit Scraping (scrape_reddit_sentiment):")
    try:
        print("   Attempting to fetch from Reddit...")
        titles = scrape_reddit_sentiment("dogecoin")
        if titles:
            print(f"   SUCCESS: Found {len(titles)} titles.")
            print(f"   Sample: {titles[0]}")
        else:
            print("   FAILURE: Could not scrape Reddit (check User-Agent or Reddit blocking).")
    except Exception as e:
        print(f"   ERROR: {e}")

    # Test Sentiment
    print("\n3. Testing Sentiment Analysis:")
    try:
        if titles:
            score = analyze_sentiment(titles)
            print(f"   SUCCESS: Sentiment Score: {score}")
        else:
            print("   SKIPPED: No titles to analyze.")
    except Exception as e:
        print(f"   ERROR: {e}")

    # Test Groq AI
    print("\n4. Testing Groq API (get_ai_insight):")
    try:
        print("   Attempting to call Groq API...")
        insight = get_ai_insight("Dogecoin", 0.5, 2.0)
        if insight != "AI analysis currently unavailable.":
            print(f"   SUCCESS: AI Insight: {insight}")
        else:
            print("   FAILURE: Groq API call failed (check API key or model availability).")
    except Exception as e:
        print(f"   ERROR: {e}")

if __name__ == "__main__":
    diagnose()
