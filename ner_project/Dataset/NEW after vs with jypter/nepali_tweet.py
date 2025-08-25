import tweepy
import pandas as pd
from tweepy import Paginator

# Replace with your credentials
api_key = "32hU4KnRaMKQJucseV6W6Fiyh"
api_secret = "RHTHQpQXC2fsSH2iY2N4WceTK2lgF5LZfMU3QlqinncU5aHpqn"
access_token = "1812301008036577281-UVxh5Q6mGeHFl4oPnadPUWnLOZ12j6"
access_token_secret = "ifH2icyoHPDyNetNa106ofOEhz3SLGQADYN37y6X3UF9W"
bearer_token = "AAAAAAAAAAAAAAAAAAAAAHBr3gEAAAAAEMX931gH%2F0QdUkHULHT3yUNw8bQ%3DvatY6ZhJFPcnxaWpOLydoWr1U1AM2l7sDn0fxeteD7AiBsiwHW"


client = tweepy.Client(bearer_token=bearer_token,
                       consumer_key=api_key,
                       consumer_secret=api_secret,
                       access_token=access_token,
                       access_token_secret=access_token_secret,
                       wait_on_rate_limit=True)

query = '(शिक्षा OR पढाइ OR विद्यालय OR कलेज OR university OR school OR college OR education OR study) lang:ne -is:retweet'

all_tweets = []
counter = 0
batch_number = 0
target = 10000

print("🚀 Starting tweet collection...")

for tweet in Paginator(client.search_recent_tweets,
                       query=query,
                       max_results=100,
                       tweet_fields=["id","text","created_at","lang"]).flatten(limit=target):

    all_tweets.append([tweet.id, tweet.text, tweet.created_at, tweet.lang])
    counter += 1

    # Save after every single request (or every 100 tweets)
    if counter % 5 == 0:
        batch_number += 1
        filename = f"edu_nepali_code_switch_batch_{batch_number}_{counter}.csv"
        df = pd.DataFrame(all_tweets, columns=["id","text","created_at","lang"])
        df.to_csv(filename, index=False, encoding="utf-8-sig")
        print(f"✅ Saved {counter} tweets to {filename}")

print(f"🎉 Done! Collected {len(all_tweets)} tweets in total.")
