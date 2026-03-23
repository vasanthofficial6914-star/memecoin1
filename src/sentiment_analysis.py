from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import nltk
from nltk.tokenize import word_tokenize

# Setup VADER analyzer
analyzer = SentimentIntensityAnalyzer()

def analyze_sentiment(texts):
    if not texts:
        return 0
    scores = [analyzer.polarity_scores(text)['compound'] for text in texts]
    avg_score = sum(scores) / len(scores)
    return avg_score

def get_sentiment_label(score):
    if score >= 0.05:
        return "Bullish"
    elif score <= -0.05:
        return "Bearish"
    else:
        return "Neutral"

if __name__ == "__main__":
    test_texts = ["Dogecoin is going to the moon!", "Avoid this scam.", "Market is steady."]
    score = analyze_sentiment(test_texts)
    print(f"Avg Sentiment Score: {score}, Label: {get_sentiment_label(score)}")
