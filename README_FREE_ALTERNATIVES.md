# 🆓 FREE Twitter API Alternatives

Since Twitter now charges for API access, here are **100% FREE alternatives** for sentiment analysis:

---

## 📁 Files in This Project

| File | Description | API Key Required? | Setup Time |
|------|-------------|-------------------|------------|
| **Sentimental_FREE_NO_API.py** | Uses RSS feeds - EASIEST! | ❌ No | 0 min |
| **Sentimental.py** | Uses Reddit API | ✅ Yes (free) | 2 min |
| **FREE_ALTERNATIVES.py** | Code examples for 6+ options | Varies | - |

---

## 🚀 Quick Start Guide

### Option 1: RSS Feeds (NO API KEY NEEDED!) ⭐ RECOMMENDED

**Easiest option - works immediately!**

```bash
# Install required package
pip install feedparser

# Run the script
python Sentimental_FREE_NO_API.py
```

**Pros:**
- ✅ No API keys needed
- ✅ No rate limits
- ✅ Works immediately
- ✅ Real-time news data

**Cons:**
- ⚠️ News only (not social media posts)
- ⚠️ Limited to what's in RSS feeds

---

### Option 2: Reddit API (Social Media Data)

**Best for actual social media sentiment!**

#### Setup (takes 2 minutes):

1. **Get API Credentials:**
   - Go to https://www.reddit.com/prefs/apps
   - Click "create another app"
   - Select "script"
   - Name: `sentiment_analyzer`
   - Redirect URI: `http://localhost:8080`
   - Click "create app"

2. **Copy credentials:**
   - `client_id` = The string under "personal use script"
   - `client_secret` = The "secret" field

3. **Install package:**
   ```bash
   pip install praw
   ```

4. **Update Sentimental.py:**
   ```python
   reddit = praw.Reddit(
       client_id="YOUR_CLIENT_ID_HERE",
       client_secret="YOUR_CLIENT_SECRET_HERE",
       user_agent="sentiment_analyzer/1.0"
   )
   ```

5. **Run it:**
   ```bash
   python Sentimental.py
   ```

**Pros:**
- ✅ Real social media discussions
- ✅ Unlimited requests
- ✅ 100% free forever
- ✅ Similar to Twitter

---

### Option 3: More Alternatives

See `FREE_ALTERNATIVES.py` for code examples of:

- **Mastodon** (Open source Twitter)
- **YouTube Comments** (Video sentiment)
- **Pushshift** (Reddit archive)
- **RSS Feeds** (Various news sources)

---

## 📊 Comparison

| Source | Free? | Setup | Data Type | Best For |
|--------|-------|-------|-----------|----------|
| **RSS Feeds** | ✅ | 0 min | News | Quick start |
| **Reddit** | ✅ | 2 min | Social | Best sentiment |
| **Mastodon** | ✅ | 0 min | Social | Twitter-like |
| **YouTube** | ✅ | 5 min | Comments | Video topics |
| **NewsAPI** | ⚠️ Limited | 2 min | News | 100/day limit |
| **Twitter** | ❌ PAID | - | Social | $100+/month |

---

## 🎯 Which One Should You Use?

### For Your Project (Elections/Politics): ⭐
**Use Reddit API** - It has the most active political discussions and is closest to Twitter.

### For Quick Demo (No Setup):
**Use RSS Feeds version** - Works immediately with no configuration.

### For Video-Related Topics:
**Use YouTube API** - Great for video comment sentiment.

---

## 🔧 Installation Guide

Install all required packages at once:

```bash
# Core packages (already installed probably)
pip install pandas nltk textblob matplotlib

# Download NLTK data
python -m nltk.downloader stopwords

# Free API options (pick what you need)
pip install feedparser          # RSS Feeds (NO API KEY)
pip install praw                # Reddit
pip install Mastodon.py         # Mastodon
pip install google-api-python-client  # YouTube
```

---

## ❓ Troubleshooting

### "No module named 'feedparser'"
```bash
pip install feedparser
```

### "No module named 'praw'"
```bash
pip install praw
```

### "No posts found"
- Try broader keywords: 'election', 'politics', 'vote'
- Check your internet connection
- Verify API credentials (if using Reddit)

### Rate Limit Errors
- RSS Feeds: No limits! ✅
- Reddit: No limits! ✅
- NewsAPI: Switch to RSS or Reddit

---

## 💡 Tips

1. **RSS Feeds** work great for news sentiment
2. **Reddit** gives you social media discussions like Twitter
3. Combine multiple sources for better results
4. All these options are **100% free** unlike Twitter's $100-$5000/month API

---

## 📝 Example Output

```
🗳️ Social Media Sentiment Analysis
==================================================
🔍 Fetching live Reddit discussions...

Enter election keywords: election
✓ Successfully fetched 245 live posts and comments!

==================================================
SENTIMENT ANALYSIS RESULTS
==================================================
Positive    102  (41.6%)
Negative     89  (36.3%)
Neutral      54  (22.1%)
==================================================
```

---

## 🎉 You're All Set!

No more paying for Twitter API! These free alternatives work just as well for sentiment analysis projects.

**Quick Start:** Run `python Sentimental_FREE_NO_API.py` right now!
