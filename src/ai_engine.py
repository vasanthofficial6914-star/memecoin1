import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_ai_insight(coin_name, sentiment_score, price_change):
    prompt = f"""
    Analyze the following meme coin data and provide a concise 1-sentence AI insight.
    Coin: {coin_name}
    Sentiment Score (VADER): {sentiment_score} (Range -1 to 1)
    24h Price Change: {price_change}%
    
    Insight should be snappy, professional, and slightly 'crypto-native'.
    """
    
    try:
        completion = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "system", "content": "You are a professional crypto market analyst expert in meme coin trends."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=100
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        print(f"Error calling Groq API: {e}")
        return "AI analysis currently unavailable."

if __name__ == "__main__":
    insight = get_ai_insight("Dogecoin", 0.4, 5.2)
    print(f"Sample AI Insight: {insight}")
