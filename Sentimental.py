import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
from textblob import TextBlob
import matplotlib.pyplot as plt
import praw

# Reddit API - 100% FREE Alternative to Twitter!
print("🗳️ Social Media Sentiment Analysis During Elections")
print("="*50)
print("🔍 Fetching live Reddit discussions...\n")

# Get search keywords from user
keywords_input = input("Enter election keywords (e.g., election, trump, biden): ")
keywords = [k.strip() for k in keywords_input.split(",")]
search_query = keywords[0]  # Use first keyword

# Reddit API setup (FREE - No payment required!)
# To get your own credentials (takes 2 minutes):
# 1. Go to https://www.reddit.com/prefs/apps
# 2. Click "create another app"
# 3. Choose "script", give it a name
# 4. Copy client_id and client_secret

reddit = praw.Reddit(
    client_id="YOUR_CLIENT_ID",          # Replace with your client_id
    client_secret="YOUR_CLIENT_SECRET",  # Replace with your client_secret
    user_agent="sentiment_analyzer/1.0"
)

print(f"🔍 Searching Reddit for: '{search_query}'")

posts = []
try:
    # Search across all of Reddit
    for submission in reddit.subreddit('all').search(search_query, limit=100, sort='new'):
        # Get post title + text
        text = submission.title
        if submission.selftext:
            text += " " + submission.selftext
        posts.append(text)
        
        # Also get top comments for more data
        submission.comments.replace_more(limit=0)
        for comment in submission.comments.list()[:3]:  # Top 3 comments per post
            posts.append(comment.body)
    
    if len(posts) == 0:
        print(f"\n❌ No posts found for keyword: '{search_query}'")
        print("Try different keywords like: 'election', 'politics', 'voting'")
        exit()
    
    print(f"✓ Successfully fetched {len(posts)} live posts and comments!")
    
except Exception as e:
    print(f"❌ Error fetching data: {e}")
    print("\n💡 Quick Setup Instructions:")
    print("1. Install: pip install praw")
    print("2. Get free API keys from: https://www.reddit.com/prefs/apps")
    print("3. Update client_id and client_secret in the code")
    exit()

df = pd.DataFrame(posts, columns=["Tweet"])

df.to_csv("raw_tweets.csv", index=False)
print("✓ Raw tweets saved to raw_tweets.csv")

stop_words = set(stopwords.words('english'))

def clean_tweet(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return " ".join(words)

df["Clean_Tweet"] = df["Tweet"].apply(clean_tweet)
print("✓ Tweets cleaned")

def get_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

df["Sentiment"] = df["Clean_Tweet"].apply(get_sentiment)
print("✓ Sentiment analysis complete")

df.to_csv("processed_tweets.csv", index=False)
print("✓ Processed tweets saved to processed_tweets.csv")

sentiment_counts = df["Sentiment"].value_counts()

# Safety check for empty dataframe
if len(df) == 0:
    print("\n❌ No data to analyze!")
    exit()

print("\n" + "="*50)
print("SENTIMENT ANALYSIS RESULTS")
print("="*50)
print(sentiment_counts)
print()
print(f"Total tweets analyzed: {len(df)}")
print(f"Positive: {sentiment_counts.get('Positive', 0)} ({sentiment_counts.get('Positive', 0)/len(df)*100:.1f}%)")
print(f"Negative: {sentiment_counts.get('Negative', 0)} ({sentiment_counts.get('Negative', 0)/len(df)*100:.1f}%)")
print(f"Neutral: {sentiment_counts.get('Neutral', 0)} ({sentiment_counts.get('Neutral', 0)/len(df)*100:.1f}%)")
print("="*50)

plt.figure(figsize=(8,8))
colors = ['#2ecc71', '#e74c3c', '#95a5a6']
plt.pie(sentiment_counts, labels=sentiment_counts.index, autopct="%1.1f%%", 
        colors=colors, startangle=90, textprops={'fontsize': 14})
plt.title("Election Twitter Sentiment Analysis", fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig("sentiment_analysis_chart.png", dpi=300, bbox_inches='tight')
print("\n✓ Chart saved to sentiment_analysis_chart.png")
plt.show()
