import tweepy
import time
import csv
import os

# ========================
# 🔑 Your Twitter API Keys
# ========================
BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAAHBr3gEAAAAAEMX931gH%2F0QdUkHULHT3yUNw8bQ%3DvatY6ZhJFPcnxaWpOLydoWr1U1AM2l7sDn0fxeteD7AiBsiwHW"

# ========================
# ⚙️ Tweepy Client
# ========================
client = tweepy.Client(bearer_token=BEARER_TOKEN, wait_on_rate_limit=True)

# ========================
# 📂 Output Folder
# ========================
output_dir = "Dataset"
os.makedirs(output_dir, exist_ok=True)

# ========================
# 🔍 Search Keywords (Code-switched Nepali + English)
# ========================
query = (
    "(school OR college OR exam OR student OR teacher OR education OR पढाइ OR "
    "शिक्षा OR किताब OR पढ्न OR क्लास OR पढ्ने) lang:ne OR lang:en"
)

# ========================
# 📥 Fetch Tweets
# ========================
def collect_tweets(max_batches=5, batch_size=5):
    all_tweets = []
    next_token = None
    total_count = 0
    batch_num = 1

    print("🚀 Starting tweet collection...")

    while batch_num <= max_batches:
        try:
            response = client.search_recent_tweets(
                query=query,
                tweet_fields=["id", "text", "lang", "created_at"],
                max_results=batch_size,
                next_token=next_token
            )

            if "data" not in response or not response.data:
                print("❌ No more tweets found.")
                break

            tweets = response.data
            all_tweets.extend([[t.id, t.text, t.lang, t.created_at] for t in tweets])
            total_count += len(tweets)

            # Save batch
            file_path = os.path.join(output_dir, f"nepali_code_switch_batch_{batch_num}_{total_count}.csv")
            with open(file_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["id", "text", "lang", "created_at"])
                writer.writerows(all_tweets)

            print(f"✅ Saved batch {batch_num} → {len(tweets)} tweets (Total: {total_count})")

            # Prepare for next batch
            batch_num += 1
            all_tweets = []  # reset after saving
            next_token = response.meta.get("next_token", None)

            if not next_token:
                print("✅ No more pages available.")
                break

            time.sleep(5)  # avoid quick successive requests

        except tweepy.TooManyRequests:
            print("⏳ Rate limit exceeded. Sleeping for 15 minutes...")
            time.sleep(15 * 60)
        except Exception as e:
            print(f"⚠️ Error: {e}")
            time.sleep(10)

    print(f"🎉 Finished! Collected {total_count} tweets in {batch_num-1} batches.")

# ========================
# 🚀 Run Collection
# ========================
collect_tweets(max_batches=5, batch_size=5)
