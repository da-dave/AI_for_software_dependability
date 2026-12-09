import feedparser
import time
import random

def check_and_parse_feed(url, max_retries=3):
    for attempt in range(max_retries):
        try:
            feed = feedparser.parse(url)
            if feed.bozo:
                print(f"Warning: Feed at {url} has parsing issues (bozo=True).")
            
            # Check if the feed structure seems valid (e.g., has entries)
            if hasattr(feed, 'entries') and len(feed.entries) > 0:
                print(f"--- Valid Feed Found for: {url} ---")
                # Print some basic feed data
                title = feed.feed.get('title', 'No Title')
                published = feed.feed.get('published', 'Unknown Date')
                print(f"Feed Title: {title}")
                print(f"Last Updated: {published}")
                # Optionally print the first entry title
                if feed.entries:
                    print(f"First Entry Title: {feed.entries[0].get('title', 'No Title')}")
                return True
            else:
                print(f"Attempt {attempt + 1}/{max_retries}: Feed at {url} appears empty or invalid structure.")
                time.sleep(random.uniform(1, 10))
        
        except Exception as e:
            print(f"Attempt {attempt + 1}/{max_retries}: Failed to parse {url}. Error: {e}")
            if attempt < max_retries - 1:
                wait_time = random.uniform(1, 10)
                print(f"Waiting {wait_time:.2f} seconds before retrying {url}...")
                time.sleep(wait_time)
            else:
                print(f"Error: Failed to parse {url} after {max_retries} attempts. Skipping.")
                return False
    return False

if __name__ == "__main__":
    urls_to_check = [
        "http://rss.cnn.com/rss/cnn_topstories.rss",  # Example valid feed
        "http://example.com/nonexistent_feed",        # Example likely invalid/404
        "http://www.nasa.gov/rss/dyn/breaking_news.rss" # Another example
    ]

    print("Starting feed validation process...\n")
    for url in urls_to_check:
        check_and_parse_feed(url)
        print("-" * 40)
    print("Process complete.")
