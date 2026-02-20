# ==========================================
# FREE ALTERNATIVES TO TWITTER API
# ==========================================
# Choose one of these options based on your needs

# OPTION 1: REDDIT API (PRAW) - RECOMMENDED ✅
# - 100% Free forever
# - Real-time social media discussions
# - Easy setup (2 minutes)
# - Setup: https://www.reddit.com/prefs/apps

"""
import praw

reddit = praw.Reddit(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET",
    user_agent="sentiment_analyzer/1.0"
)

posts = []
for submission in reddit.subreddit('all').search('election', limit=100):
    posts.append(submission.title + " " + submission.selftext)
"""

# ==========================================

# OPTION 2: MASTODON API - Twitter Alternative ✅
# - 100% Free and open source
# - No API limits
# - Similar to Twitter
# - Install: pip install Mastodon.py

"""
from mastodon import Mastodon

mastodon = Mastodon(
    api_base_url='https://mastodon.social'  # Free public instance
)

posts = []
results = mastodon.timeline_hashtag('election', limit=100)
for post in results:
    posts.append(post['content'])
"""

# ==========================================

# OPTION 3: PUSHSHIFT REDDIT API ✅
# - Free, no authentication needed
# - Historical data available
# - Install: pip install psaw

"""
from psaw import PushshiftAPI

api = PushshiftAPI()
posts = []

# Get Reddit submissions
submissions = api.search_submissions(q='election', limit=100)
for submission in submissions:
    posts.append(submission.title + " " + submission.selftext)
"""

# ==========================================

# OPTION 4: YOUTUBE COMMENTS ✅
# - Free (Google Cloud free tier)
# - Good for political sentiment
# - Install: pip install google-api-python-client

"""
from googleapiclient.discovery import build

api_key = "YOUR_YOUTUBE_API_KEY"  # Get from Google Cloud Console
youtube = build('youtube', 'v3', developerKey=api_key)

# Search for videos
search_response = youtube.search().list(
    q='election',
    part='id',
    maxResults=10,
    type='video'
).execute()

posts = []
for item in search_response['items']:
    video_id = item['id']['videoId']
    
    # Get comments
    comments = youtube.commentThreads().list(
        part='snippet',
        videoId=video_id,
        maxResults=100
    ).execute()
    
    for comment in comments['items']:
        text = comment['snippet']['topLevelComment']['snippet']['textDisplay']
        posts.append(text)
"""

# ==========================================

# OPTION 5: NEWS API (Current in your code)
# - Free tier: 100 requests/day
# - News articles only (not social media)
# - Already implemented in your code

"""
import requests

api_key = "YOUR_API_KEY"
url = f"https://newsapi.org/v2/everything?q=election&apiKey={api_key}"
response = requests.get(url)
articles = response.json()['articles']
posts = [article['title'] + " " + article['description'] for article in articles]
"""

# ==========================================

# OPTION 6: RSS FEEDS - No API needed! ✅
# - Completely free
# - No authentication
# - Install: pip install feedparser

"""
import feedparser

# Example: BBC News RSS feed
feed = feedparser.parse('http://feeds.bbci.co.uk/news/politics/rss.xml')

posts = []
for entry in feed.entries:
    posts.append(entry.title + " " + entry.summary)
"""

# ==========================================

# COMPARISON TABLE:
# 
# Source        | Free? | Setup Time | Data Type      | Best For
# --------------|-------|------------|----------------|------------------
# Reddit        | ✅    | 2 min      | Social Media   | General sentiment
# Mastodon      | ✅    | 0 min      | Social Media   | Twitter-like data
# Pushshift     | ✅    | 0 min      | Reddit Archive | Historical data
# YouTube       | ✅    | 5 min      | Comments       | Video reactions
# NewsAPI       | ⚠️    | 2 min      | News Articles  | News sentiment
# RSS Feeds     | ✅    | 0 min      | News Articles  | Simple news data

print("✅ All these alternatives are FREE!")
print("📖 See code comments above for implementation details")
