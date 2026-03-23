import requests
import pandas as pd
import time

def get_coin_price(coin_id="dogecoin"):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id}&vs_currencies=usd&include_24hr_change=true"
    try:
        response = requests.get(url)
        data = response.json()
        return data[coin_id]['usd'], data[coin_id]['usd_24h_change']
    except Exception as e:
        print(f"Error fetching CoinGecko data: {e}")
        return None, None

def get_coin_list():
    # Return a list of popular meme coins
    return ["dogecoin", "shiba-inu", "pepe", "floki", "bonk"]

def scrape_reddit_sentiment(subreddit="dogecoin", limit=10):
    # This is a simplified scraper using the JSON endpoint of subreddits
    url = f"https://www.reddit.com/r/{subreddit}/new.json?limit={limit}"
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers)
        posts = response.json()['data']['children']
        titles = [post['data']['title'] for post in posts]
        return titles
    except Exception as e:
        print(f"Error scraping Reddit: {e}")
        return []

if __name__ == "__main__":
    price, change = get_coin_price()
    print(f"Doge Price: {price}, Change: {change}%")
    titles = scrape_reddit_sentiment()
    print(f"Latest Titles: {titles[:2]}")
