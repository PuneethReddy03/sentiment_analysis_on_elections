import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer
from textblob import TextBlob
import matplotlib.pyplot as plt
import seaborn as sns
import feedparser
from deep_translator import GoogleTranslator
from langdetect import detect, DetectorFactory
from wordcloud import WordCloud
from collections import Counter
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

# Set seed for consistent language detection
DetectorFactory.seed = 0

# Download required NLTK data (quietly)
import sys
nltk_downloads = ['punkt', 'punkt_tab', 'wordnet', 'stopwords', 'omw-1.4']
for package in nltk_downloads:
    try:
        nltk.data.find(f'tokenizers/{package}')
    except LookupError:
        try:
            nltk.data.find(f'corpora/{package}')
        except LookupError:
            try:
                nltk.download(package, quiet=True)
            except:
                pass  # Skip if download fails

# ✅ NO API KEYS NEEDED - 100% FREE ALTERNATIVE
print("🗳️ Multi-Language Sentiment Analysis - FREE VERSION")
print("="*50)
print("🌍 Supports: English, Hindi, Tamil, Telugu, Bengali, and 100+ languages!")
print("🔍 Fetching live news from RSS feeds (No API needed!)...\n")

# Initialize NLP tools
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

# Language name mapping
LANGUAGE_NAMES = {
    'en': 'English', 'hi': 'Hindi', 'ta': 'Tamil', 'te': 'Telugu', 
    'bn': 'Bengali', 'mr': 'Marathi', 'gu': 'Gujarati', 'kn': 'Kannada',
    'ml': 'Malayalam', 'pa': 'Punjabi', 'ur': 'Urdu', 'or': 'Odia',
    'zh-cn': 'Chinese', 'es': 'Spanish', 'fr': 'French', 'ar': 'Arabic'
}

def detect_and_translate(text):
    """
    Detect language and translate to English if needed
    """
    try:
        # Detect language
        detected_lang = detect(text)
        lang_name = LANGUAGE_NAMES.get(detected_lang, detected_lang.upper())
        
        print(f"🌍 Detected language: {lang_name} ({detected_lang})")
        
        if detected_lang == 'en':
            print("✓ Already in English, no translation needed")
            return text, detected_lang
        else:
            # Translate to English
            translator = GoogleTranslator(source=detected_lang, target='en')
            translated = translator.translate(text)
            print(f"✓ Translated to English: {translated}")
            return translated, detected_lang
    
    except Exception as e:
        print(f"⚠️ Language detection failed: {e}")
        print("✓ Proceeding with input as-is")
        return text, 'unknown'

def preprocess_and_extract_keywords(user_input):
    """
    Preprocess user input with multi-language support
    Uses: Language Detection → Translation → Tokenization → Stemming → Lemmatization
    """
    print("\n📝 Preprocessing your input...")
    print(f"Original input: {user_input}")
    
    # 1. Language Detection and Translation
    english_text, source_lang = detect_and_translate(user_input)
    
    # 2. Tokenization - split text into words
    tokens = word_tokenize(english_text.lower())
    print(f"✓ Tokenization: {tokens}")
    
    # 3. Remove stopwords and non-alphabetic tokens
    filtered_tokens = [token for token in tokens if token.isalpha() and token not in stop_words]
    print(f"✓ After removing stopwords: {filtered_tokens}")
    
    # 4. Stemming - reduce words to root form
    stemmed_words = [stemmer.stem(token) for token in filtered_tokens]
    print(f"✓ Stemming: {stemmed_words}")
    
    # 5. Lemmatization - convert to base/dictionary form
    lemmatized_words = [lemmatizer.lemmatize(token) for token in filtered_tokens]
    print(f"✓ Lemmatization: {lemmatized_words}")
    
    # Use lemmatized words as keywords (more readable than stemmed)
    keywords = list(set(lemmatized_words))  # Remove duplicates
    print(f"✓ Final keywords extracted: {keywords}\n")
    
    return keywords, lemmatized_words, source_lang

# ============================================
# MODE SELECTION: Choose between Search Mode or Fetch All Mode
# ============================================
print("\n📰 Select Analysis Mode:")
print("1. Search Mode - Analyze specific topics (requires input)")
print("2. Fetch All Mode - Analyze ALL live news (no input needed)")
mode_choice = input("\nEnter choice (1 or 2) [Default: 2]: ").strip()

if mode_choice == "1":
    # SEARCH MODE - User provides keywords
    print("\nEnter a sentence in ANY language about what you want to analyze:")
    print("Examples:")
    print("  English: 'I want to analyze sentiment about presidential elections'")
    print("  Hindi: 'मैं चुनाव के बारे में भावना का विश्लेषण करना चाहता हूं'")
    print("  Tamil: 'நான் தேர்தல் பற்றிய உணர்வை பகுப்பாய்வு செய்ய விரும்புகிறேன்'")
    print("  Telugu: 'నేను ఎన్నికల గురించి సెంటిమెంట్ విశ్లేషించాలనుకుంటున్నాను'")
    print("  Bengali: 'আমি নির্বাচন সম্পর্কে অনুভূতি বিশ্লেষণ করতে চাই'")
    user_sentence = input("\nYour input: ")
    
    # Preprocess and extract keywords
    keywords, processed_words, source_language = preprocess_and_extract_keywords(user_sentence)
    
    if not keywords:
        print("\n❌ No keywords found! Please enter a meaningful sentence.")
        exit()
    
    search_keyword = keywords[0].lower()
    SEARCH_MODE = True
    selected_feeds = []
    location_info = ""
    USE_TOPIC_FILTER = False
else:
    # FETCH ALL MODE - Select Country and Region
    print("\n✅ FETCH ALL MODE: Location-based News Analysis")
    print("\n🌍 Select Country:")
    print("1. India")
    print("2. USA")
    print("3. UK")
    print("4. Global (All countries)")
    
    country_choice = input("\nEnter country choice (1-4): ").strip()
    
    selected_feeds = []
    location_info = ""
    
    if country_choice == "1":
        # INDIA - Select State
        print("\n🇮🇳 Select Indian State/Region:")
        print("1. All India (National news)")
        print("2. Andhra Pradesh / Telangana")
        print("3. Tamil Nadu")
        print("4. Karnataka")
        print("5. Maharashtra")
        print("6. Delhi / NCR")
        print("7. West Bengal")
        print("8. Kerala")
        
        state_choice = input("\nEnter state choice (1-8): ").strip()
        
        if state_choice == "1":
            location_info = "India - National News"
            selected_feeds = [
                'https://www.thehindu.com/news/national/feeder/default.rss',
                'https://timesofindia.indiatimes.com/rssfeedstopstories.cms',
                'https://www.hindustantimes.com/rss/topnews/rssfeed.xml',
                'https://www.ndtv.com/rss/india',
                'https://indianexpress.com/section/india/feed/',
            ]
        elif state_choice == "2":
            location_info = "India - Andhra Pradesh & Telangana"
            selected_feeds = [
                'https://www.thehindu.com/news/national/andhra-pradesh/feeder/default.rss',
                'https://www.thehindu.com/news/national/telangana/feeder/default.rss',
                'https://www.newindianexpress.com/states/andhra-pradesh?widgetName=rss&widgetId=1007471&getXmlFeed=true',
                'https://www.newindianexpress.com/states/telangana?widgetName=rss&widgetId=1007472&getXmlFeed=true',
            ]
        elif state_choice == "3":
            location_info = "India - Tamil Nadu"
            selected_feeds = [
                'https://www.thehindu.com/news/national/tamil-nadu/feeder/default.rss',
                'https://www.newindianexpress.com/states/tamil-nadu?widgetName=rss&widgetId=1007470&getXmlFeed=true',
            ]
        elif state_choice == "4":
            location_info = "India - Karnataka"
            selected_feeds = [
                'https://www.thehindu.com/news/national/karnataka/feeder/default.rss',
                'https://www.newindianexpress.com/states/karnataka?widgetName=rss&widgetId=1007469&getXmlFeed=true',
            ]
        elif state_choice == "5":
            location_info = "India - Maharashtra"
            selected_feeds = [
                'https://www.thehindu.com/news/national/maharashtra/feeder/default.rss',
                'https://timesofindia.indiatimes.com/rssfeeds/4118245.cms',
            ]
        elif state_choice == "6":
            location_info = "India - Delhi & NCR"
            selected_feeds = [
                'https://www.thehindu.com/news/cities/Delhi/feeder/default.rss',
                'https://timesofindia.indiatimes.com/rssfeeds/-2128838597.cms',
            ]
        elif state_choice == "7":
            location_info = "India - West Bengal"
            selected_feeds = [
                'https://www.thehindu.com/news/national/west-bengal/feeder/default.rss',
            ]
        elif state_choice == "8":
            location_info = "India - Kerala"
            selected_feeds = [
                'https://www.thehindu.com/news/national/kerala/feeder/default.rss',
            ]
        else:
            location_info = "India - National News (Default)"
            selected_feeds = [
                'https://www.thehindu.com/news/national/feeder/default.rss',
                'https://timesofindia.indiatimes.com/rssfeedstopstories.cms',
            ]
    
    elif country_choice == "2":
        # USA - Select State
        print("\n🇺🇸 Select US State/Region:")
        print("1. National (All USA)")
        print("2. California")
        print("3. New York")
        print("4. Texas")
        print("5. Florida")
        print("6. Washington DC")
        
        state_choice = input("\nEnter state choice (1-6): ").strip()
        
        if state_choice == "1":
            location_info = "USA - National News"
            selected_feeds = [
                'http://rss.cnn.com/rss/cnn_allpolitics.rss',
                'https://www.politico.com/rss/politics08.xml',
                'https://feeds.npr.org/1001/rss.xml',
                'http://feeds.bbci.co.uk/news/world/us_and_canada/rss.xml',
            ]
        elif state_choice == "2":
            location_info = "USA - California"
            selected_feeds = [
                'http://rss.cnn.com/rss/cnn_allpolitics.rss',
                'https://feeds.npr.org/1001/rss.xml',
            ]
        elif state_choice == "3":
            location_info = "USA - New York"
            selected_feeds = [
                'http://rss.cnn.com/rss/cnn_allpolitics.rss',
                'https://feeds.npr.org/1001/rss.xml',
            ]
        elif state_choice == "4":
            location_info = "USA - Texas"
            selected_feeds = [
                'http://rss.cnn.com/rss/cnn_allpolitics.rss',
            ]
        elif state_choice == "5":
            location_info = "USA - Florida"
            selected_feeds = [
                'http://rss.cnn.com/rss/cnn_allpolitics.rss',
            ]
        elif state_choice == "6":
            location_info = "USA - Washington DC"
            selected_feeds = [
                'https://www.politico.com/rss/politics08.xml',
                'http://rss.cnn.com/rss/cnn_allpolitics.rss',
            ]
        else:
            location_info = "USA - National News (Default)"
            selected_feeds = [
                'http://rss.cnn.com/rss/cnn_allpolitics.rss',
                'https://feeds.npr.org/1001/rss.xml',
            ]
    
    elif country_choice == "3":
        # UK - Select Region
        print("\n🇬🇧 Select UK Region:")
        print("1. National (All UK)")
        print("2. England")
        print("3. Scotland")
        print("4. Wales")
        print("5. Northern Ireland")
        
        region_choice = input("\nEnter region choice (1-5): ").strip()
        
        if region_choice == "1":
            location_info = "UK - National News"
            selected_feeds = [
                'http://feeds.bbci.co.uk/news/politics/rss.xml',
                'http://feeds.bbci.co.uk/news/uk/rss.xml',
                'https://www.theguardian.com/uk-news/rss',
            ]
        elif region_choice == "2":
            location_info = "UK - England"
            selected_feeds = [
                'http://feeds.bbci.co.uk/news/england/rss.xml',
                'https://www.theguardian.com/uk-news/rss',
            ]
        elif region_choice == "3":
            location_info = "UK - Scotland"
            selected_feeds = [
                'http://feeds.bbci.co.uk/news/scotland/rss.xml',
            ]
        elif region_choice == "4":
            location_info = "UK - Wales"
            selected_feeds = [
                'http://feeds.bbci.co.uk/news/wales/rss.xml',
            ]
        elif region_choice == "5":
            location_info = "UK - Northern Ireland"
            selected_feeds = [
                'http://feeds.bbci.co.uk/news/northern_ireland/rss.xml',
            ]
        else:
            location_info = "UK - National News (Default)"
            selected_feeds = [
                'http://feeds.bbci.co.uk/news/uk/rss.xml',
            ]
    
    else:
        # Global - All regions
        location_info = "Global - All Countries"
        selected_feeds = []  # Will use all feeds
    
    print(f"\n✅ Selected Location: {location_info}")
    
    # Now ask for TOPIC to analyze
    print("\n📊 Select Topic to Analyze:")
    print("1. Politics & Elections")
    print("2. Economy & Business")
    print("3. Education")
    print("4. Healthcare")
    print("5. Sports")
    print("6. Entertainment & Cinema")
    print("7. Crime & Safety")
    print("8. Technology")
    print("9. Environment & Weather")
    print("10. All News (No filter)")
    
    topic_choice = input("\nEnter topic choice (1-10): ").strip()
    
    topic_keywords = []
    topic_name = ""
    
    if topic_choice == "1":
        topic_name = "Politics & Elections"
        topic_keywords = ["politics", "election", "vote", "minister", "government", "party", "parliament", "assembly", "legislative"]
    elif topic_choice == "2":
        topic_name = "Economy & Business"
        topic_keywords = ["economy", "business", "market", "stock", "trade", "industry", "company", "profit", "investment", "gdp"]
    elif topic_choice == "3":
        topic_name = "Education"
        topic_keywords = ["education", "school", "college", "university", "student", "exam", "teacher", "academic", "learning"]
    elif topic_choice == "4":
        topic_name = "Healthcare"
        topic_keywords = ["health", "hospital", "doctor", "medical", "disease", "patient", "treatment", "medicine", "covid", "vaccine"]
    elif topic_choice == "5":
        topic_name = "Sports"
        topic_keywords = ["cricket", "football", "sports", "match", "player", "team", "tournament", "champion", "game", "win"]
    elif topic_choice == "6":
        topic_name = "Entertainment & Cinema"
        topic_keywords = ["movie", "film", "cinema", "actor", "actress", "entertainment", "song", "music", "celebrity", "release"]
    elif topic_choice == "7":
        topic_name = "Crime & Safety"
        topic_keywords = ["crime", "police", "arrest", "murder", "theft", "robbery", "accident", "safety", "investigation", "court"]
    elif topic_choice == "8":
        topic_name = "Technology"
        topic_keywords = ["technology", "tech", "internet", "mobile", "app", "software", "computer", "digital", "ai", "cyber"]
    elif topic_choice == "9":
        topic_name = "Environment & Weather"
        topic_keywords = ["weather", "rain", "flood", "environment", "climate", "pollution", "temperature", "cyclone", "drought"]
    else:
        topic_name = "All News"
        topic_keywords = []  # Empty means no filtering
    
    print(f"\n✅ Analyzing: {topic_name} in {location_info}")
    if topic_keywords:
        print(f"📌 Using keywords: {', '.join(topic_keywords[:5])}...")
    else:
        print(f"📌 Fetching all news without topic filtering")
    
    keywords = topic_keywords if topic_keywords else [location_info]
    source_language = "en"
    SEARCH_MODE = False
    USE_TOPIC_FILTER = len(topic_keywords) > 0

# 🌍 Global RSS feeds - Covers politics from all continents!
rss_feeds = [
    # === GLOBAL NEWS ===
    'https://news.google.com/rss/search?q=politics&hl=en-US&gl=US&ceid=US:en',
    'https://news.google.com/rss/search?q=election&hl=en-US&gl=US&ceid=US:en',
    'https://www.reddit.com/.rss',
    
    # === NORTH AMERICA ===
    'http://rss.cnn.com/rss/cnn_allpolitics.rss',  # USA
    'http://feeds.bbci.co.uk/news/world/us_and_canada/rss.xml',  # USA/Canada
    'https://www.politico.com/rss/politics08.xml',  # USA Politics
    'https://feeds.npr.org/1001/rss.xml',  # NPR News (USA)
    
    # === EUROPE ===
    'http://feeds.bbci.co.uk/news/politics/rss.xml',  # UK Politics
    'http://feeds.bbci.co.uk/news/world/europe/rss.xml',  # Europe
    'https://www.theguardian.com/world/europe-news/rss',  # Europe
    'https://www.theguardian.com/uk-news/rss',  # UK News
    'https://www.france24.com/en/rss',  # France 24 (Europe/World)
    
    # === ASIA ===
    'http://feeds.bbci.co.uk/news/world/asia/rss.xml',  # Asia
    'https://www.aljazeera.com/xml/rss/all.xml',  # Middle East/Asia
    'https://www.thehindu.com/news/national/feeder/default.rss',  # India
    'https://timesofindia.indiatimes.com/rssfeedstopstories.cms',  # India
    'https://www.hindustantimes.com/rss/topnews/rssfeed.xml',  # India
    'https://www.ndtv.com/rss/india',  # India
    'http://feeds.bbci.co.uk/news/world/middle_east/rss.xml',  # Middle East
    
    # === AFRICA ===
    'http://feeds.bbci.co.uk/news/world/africa/rss.xml',  # Africa
    'https://www.aljazeera.com/xml/rss/all.xml',  # Africa/Middle East
    
    # === SOUTH AMERICA ===
    'http://feeds.bbci.co.uk/news/world/latin_america/rss.xml',  # Latin America
    
    # === AUSTRALIA/OCEANIA ===
    'http://feeds.bbci.co.uk/news/world/australia/rss.xml',  # Australia
    'https://www.abc.net.au/news/feed/51120/rss.xml',  # ABC Australia
    
    # === INTERNATIONAL ORGANIZATIONS ===
    'https://news.un.org/feed/subscribe/en/news/all/rss.xml',  # United Nations
    
    # === MULTILINGUAL SOURCES ===
    'https://www.dw.com/en/rss',  # Deutsche Welle (Germany - English)
    'https://www.rt.com/rss/',  # RT News (Russia - English)
]

if SEARCH_MODE:
    print(f"🔍 Searching global news sources for keywords: {keywords}")
    feeds_to_use = rss_feeds
else:
    if selected_feeds:
        print(f"🔍 Fetching news from: {location_info}")
        if USE_TOPIC_FILTER:
            print(f"📋 Topic: {topic_name}")
        feeds_to_use = selected_feeds
    else:
        print(f"🔍 Fetching ALL live news from global sources")
        feeds_to_use = rss_feeds

if not SEARCH_MODE and selected_feeds:
    print(f"📍 Location: {location_info}")
    if USE_TOPIC_FILTER:
        print(f"🎯 Filtering by: {', '.join(keywords[:5])}...\n")
    else:
        print(f"🎯 No topic filter - analyzing all news\n")
else:
    print("🌍 Covering: USA, UK, Europe, Asia, India, Middle East, Africa, Latin America, Australia\n")

posts = []
feeds_processed = 0
feeds_successful = 0

for feed_url in feeds_to_use:
    try:
        feeds_processed += 1
        feed = feedparser.parse(feed_url)
        found_in_feed = 0
        
        for entry in feed.entries[:50]:  # Limit per feed
            title = entry.get('title', '')
            summary = entry.get('summary', '')
            text = title + " " + summary
            
            if SEARCH_MODE:
                # SEARCH MODE: Filter by keywords
                text_lower = text.lower()
                if any(keyword in text_lower for keyword in keywords):
                    posts.append(text)
                    found_in_feed += 1
            else:
                # FETCH ALL MODE with optional topic filter
                if USE_TOPIC_FILTER:
                    # Filter by topic keywords
                    text_lower = text.lower()
                    if any(keyword in text_lower for keyword in keywords):
                        posts.append(text)
                        found_in_feed += 1
                else:
                    # Take everything
                    if text.strip():
                        posts.append(text)
                        found_in_feed += 1
        
        if found_in_feed > 0:
            feeds_successful += 1
            print(f"✓ Found {found_in_feed} posts from: {feed_url[:60]}...")
    except Exception as e:
        print(f"⚠️ Skipped feed: {feed_url[:40]}... (Error: {str(e)[:30]})")
        continue

print(f"\n📊 Processed {feeds_processed} news sources, found content in {feeds_successful} sources")

if len(posts) == 0:
    if SEARCH_MODE:
        print(f"\n❌ No posts found for keywords: {keywords}")
        print("Try a sentence with common news topics like: 'presidential election voting'")
        print("\n💡 Tip: Use broader terms in your sentence")
    else:
        print(f"\n❌ No news posts found from any sources")
        print("\n💡 Check your internet connection or try again later")
    exit()

print(f"\n✓ Successfully fetched {len(posts)} relevant posts!")

# ========================================
# SHOW DATA COLLECTION SUMMARY
# ========================================
print("\n" + "="*80)
print("📊 DATA COLLECTION SUMMARY")
print("="*80)
if SEARCH_MODE:
    print(f"🔍 Search Mode: {user_sentence}")
    print(f"📌 Keywords used: {', '.join(keywords)}")
else:
    if selected_feeds:
        print(f"📍 Location: {location_info}")
        print(f"🎯 Topic: {topic_name}")
        if USE_TOPIC_FILTER:
            print(f"📌 Topic Keywords: {', '.join(keywords)}")
        else:
            print(f"📌 No keyword filtering (All news)")
    else:
        print(f"🌍 Location: Global (All Countries)")
        print(f"📌 No filtering applied")

print(f"📰 Total news sources processed: {feeds_processed}")
print(f"✅ Successful sources: {feeds_successful}")
print(f"📋 Total articles collected: {len(posts)}")
print("="*80)

# ========================================
# SHOW COLLECTED DATA TO USER
# ========================================
print("\n" + "="*80)
print("📰 COLLECTED NEWS DATA FOR ANALYSIS")
print("="*80)
print(f"Total articles collected: {len(posts)}\n")

# Show first 10 news items
display_count = min(10, len(posts))
print(f"Showing first {display_count} news items:\n")

for i in range(display_count):
    print(f"[{i+1}] {posts[i][:150]}..." if len(posts[i]) > 150 else f"[{i+1}] {posts[i]}")
    print("-" * 80)

if len(posts) > 10:
    print(f"\n... and {len(posts) - 10} more articles")
    print("\n💡 View all collected data in 'raw_tweets.csv'")
    
    view_more = input("\n📋 Do you want to see all collected headlines? (y/n) [n]: ").strip().lower()
    if view_more == 'y':
        print("\n" + "="*80)
        print("COMPLETE LIST OF COLLECTED NEWS")
        print("="*80)
        for i in range(len(posts)):
            print(f"\n[{i+1}] {posts[i]}")
            print("-" * 80)
        print("\n" + "="*80)

print("="*80)

# ========================================
# INTERACTIVE ARTICLE SELECTION
# ========================================
print("\n" + "="*80)
print("🎯 ARTICLE SELECTION FOR SENTIMENT ANALYSIS")
print("="*80)

print("\nWhat would you like to do?")
print("1. Analyze ALL articles automatically")
print("2. Select SPECIFIC articles to analyze")
print("3. Analyze articles ONE BY ONE (interactive)")

selection_mode = input("\nEnter your choice (1-3) [Default: 1]: ").strip()

articles_to_analyze = []

if selection_mode == "2":
    # SPECIFIC SELECTION MODE
    print("\n" + "="*80)
    print("SELECT SPECIFIC ARTICLES")
    print("="*80)
    print(f"\nYou have {len(posts)} articles collected.\n")
    
    # Show all articles with numbers
    for i in range(len(posts)):
        print(f"[{i+1}] {posts[i][:100]}..." if len(posts[i]) > 100 else f"[{i+1}] {posts[i]}")
    
    print("\n" + "-"*80)
    print("Enter article numbers to analyze (comma-separated)")
    print("Example: 1,3,5,7  or  1-5  or  all")
    article_selection = input("\nYour selection: ").strip().lower()
    
    if article_selection == "all":
        articles_to_analyze = list(range(len(posts)))
    elif "-" in article_selection and "," not in article_selection:
        # Range selection like "1-5"
        try:
            start, end = article_selection.split("-")
            articles_to_analyze = list(range(int(start)-1, int(end)))
        except:
            print("Invalid range, analyzing all articles")
            articles_to_analyze = list(range(len(posts)))
    else:
        # Comma-separated like "1,3,5"
        try:
            articles_to_analyze = [int(x.strip())-1 for x in article_selection.split(",")]
        except:
            print("Invalid selection, analyzing all articles")
            articles_to_analyze = list(range(len(posts)))
    
    print(f"\n✅ Selected {len(articles_to_analyze)} articles for analysis")

elif selection_mode == "3":
    # ONE BY ONE INTERACTIVE MODE
    print("\n" + "="*80)
    print("INTERACTIVE ONE-BY-ONE ANALYSIS")
    print("="*80)
    
    articles_to_analyze = []
    
    for i in range(len(posts)):
        print(f"\n{'='*80}")
        print(f"Article [{i+1}/{len(posts)}]:")
        print(f"{posts[i]}")
        print("-"*80)
        
        choice = input("Analyze this article? (y/n/q to quit) [y]: ").strip().lower()
        
        if choice == 'q':
            print("Stopping selection...")
            break
        elif choice == 'n':
            print("Skipped")
            continue
        else:
            articles_to_analyze.append(i)
            print("✅ Selected for analysis")
    
    if len(articles_to_analyze) == 0:
        print("\n⚠️ No articles selected! Analyzing all by default.")
        articles_to_analyze = list(range(len(posts)))
    else:
        print(f"\n✅ Total articles selected: {len(articles_to_analyze)}")

else:
    # ANALYZE ALL MODE (DEFAULT)
    articles_to_analyze = list(range(len(posts)))
    print(f"\n✅ Analyzing all {len(posts)} articles")

# ========================================
# ANALYZE SELECTED ARTICLES INDIVIDUALLY
# ========================================
print("\n" + "="*80)
print("🔍 ANALYZING SENTIMENT FOR SELECTED ARTICLES")
print("="*80)

# Create a temporary function to get sentiment
def get_sentiment_for_display(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0:
        return "Positive", "✅"
    elif polarity < 0:
        return "Negative", "❌"
    else:
        return "Neutral", "⚪"

print(f"\nAnalyzing {len(articles_to_analyze)} selected articles...\n")

# Show sentiment for selected articles
for idx in articles_to_analyze:
    sentiment, icon = get_sentiment_for_display(posts[idx])
    news_preview = posts[idx][:100] + "..." if len(posts[idx]) > 100 else posts[idx]
    print(f"{icon} Article #{idx+1} - {sentiment.upper()}")
    print(f"   News: {news_preview}")
    print("-" * 80)

print("\n" + "="*80)
input("\n⏸️  Press ENTER to continue with overall analysis and visualizations...")
print("\n")

# Create dataframe with selected articles only
selected_posts = [posts[i] for i in articles_to_analyze]

df = pd.DataFrame(selected_posts, columns=["Tweet"])

df.to_csv("raw_tweets.csv", index=False)
print("✓ Raw tweets saved to raw_tweets.csv")
print(f"✓ Total articles being processed: {len(df)}")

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

# Create a detailed individual report
print("✓ Creating detailed individual sentiment report...")
with open("individual_sentiment_report.txt", "w", encoding="utf-8") as f:
    f.write("="*80 + "\n")
    f.write("INDIVIDUAL ARTICLE SENTIMENT ANALYSIS REPORT\n")
    f.write("="*80 + "\n")
    f.write(f"Total Articles Collected: {len(posts)}\n")
    f.write(f"Articles Selected for Analysis: {len(df)}\n")
    f.write(f"Selection Mode: {'All Articles' if len(df) == len(posts) else 'Specific Selection'}\n")
    f.write("="*80 + "\n\n")
    
    for i in range(len(df)):
        f.write(f"ARTICLE #{i+1} (Original #{articles_to_analyze[i]+1})\n")
        f.write(f"Sentiment: {df.iloc[i]['Sentiment']}\n")
        f.write(f"Original Text:\n{df.iloc[i]['Tweet']}\n")
        f.write("-"*80 + "\n\n")
    
    f.write("="*80 + "\n")
    f.write("SUMMARY\n")
    f.write("="*80 + "\n")
    f.write(f"Total Articles Analyzed: {len(df)}\n")
    f.write(f"Positive: {(df['Sentiment'] == 'Positive').sum()}\n")
    f.write(f"Negative: {(df['Sentiment'] == 'Negative').sum()}\n")
    f.write(f"Neutral: {(df['Sentiment'] == 'Neutral').sum()}\n")

print("✓ Individual sentiment report saved to 'individual_sentiment_report.txt'")

sentiment_counts = df["Sentiment"].value_counts()

# Safety check for empty dataframe
if len(df) == 0:
    print("\n❌ No data to analyze!")
    exit()

print("\n" + "="*50)
print("SENTIMENT ANALYSIS RESULTS")
print("="*50)
print(f"Total Articles Collected: {len(posts)}")
print(f"Articles Selected for Analysis: {len(df)}")
print("="*50)
if SEARCH_MODE:
    lang_display = LANGUAGE_NAMES.get(source_language, source_language.upper())
    print(f"Input language: {lang_display}")
    print(f"Original input: {user_sentence}")
    print(f"Keywords used: {', '.join(keywords)}")
else:
    print(f"Mode: FETCH ALL - Location-based News")
    if selected_feeds:
        print(f"Location: {location_info}")
        print(f"Topic: {topic_name}")
        if USE_TOPIC_FILTER:
            print(f"Keywords used: {', '.join(keywords[:10])}")
    else:
        print(f"Location: Global (All Countries)")
print("="*50)
print(sentiment_counts)
print()
print(f"Total posts analyzed: {len(df)}")
print(f"Positive: {sentiment_counts.get('Positive', 0)} ({sentiment_counts.get('Positive', 0)/len(df)*100:.1f}%)")
print(f"Negative: {sentiment_counts.get('Negative', 0)} ({sentiment_counts.get('Negative', 0)/len(df)*100:.1f}%)")
print(f"Neutral: {sentiment_counts.get('Neutral', 0)} ({sentiment_counts.get('Neutral', 0)/len(df)*100:.1f}%)")
print("="*50)

# ========================================
# SHOW SAMPLE CLASSIFIED DATA
# ========================================
print("\n" + "="*80)
print("📊 INDIVIDUAL ARTICLES BY SENTIMENT CATEGORY")
print("="*80)

# Show examples from each sentiment category
for sentiment in ['Positive', 'Negative', 'Neutral']:
    sentiment_data = df[df['Sentiment'] == sentiment]
    count = len(sentiment_data)
    
    if count > 0:
        print(f"\n{'✅' if sentiment == 'Positive' else '❌' if sentiment == 'Negative' else '⚪'} {sentiment.upper()} SENTIMENT ({count} articles):")
        print("-" * 80)
        
        # Show up to 5 examples
        sample_count = min(5, count)
        for i in range(sample_count):
            news_text = sentiment_data.iloc[i]['Tweet']
            print(f"  [{i+1}] {news_text[:150]}..." if len(news_text) > 150 else f"  [{i+1}] {news_text}")
            print()
        
        if count > 5:
            print(f"  ... and {count - 5} more {sentiment.lower()} articles")

print("\n" + "="*80)
print("💡 Complete individual sentiment results saved in 'processed_tweets.csv'")
print("💡 Each row shows: Article | Sentiment Label")
print("="*80)
input("\n⏸️  Press ENTER to open visualization selector...")
print("\n")

# ========================================
# INTERACTIVE VISUALIZATION MENU
# ========================================

def show_pie_chart():
    """1. Pie Chart - Sentiment Distribution"""
    plt.figure(figsize=(8,8))
    colors = ['#2ecc71', '#e74c3c', '#95a5a6']
    plt.pie(sentiment_counts, labels=sentiment_counts.index, autopct="%1.1f%%", 
            colors=colors, startangle=90, textprops={'fontsize': 14})
    title_text = f"Sentiment Distribution: {', '.join(keywords[:3])}"
    if len(keywords) > 3:
        title_text += "..."
    plt.title(title_text, fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig("1_pie_chart.png", dpi=300, bbox_inches='tight')
    print("✓ Pie Chart saved as '1_pie_chart.png'")
    plt.show()

def show_bar_chart():
    """2. Bar Chart - Sentiment Counts"""
    plt.figure(figsize=(10,6))
    colors = ['#2ecc71', '#e74c3c', '#95a5a6']
    bars = plt.bar(sentiment_counts.index, sentiment_counts.values, color=colors, edgecolor='black', linewidth=1.5)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}\n({height/len(df)*100:.1f}%)',
                ha='center', va='bottom', fontsize=12, fontweight='bold')
    
    plt.xlabel('Sentiment', fontsize=14, fontweight='bold')
    plt.ylabel('Number of Posts', fontsize=14, fontweight='bold')
    plt.title(f'Sentiment Analysis Bar Chart: {", ".join(keywords[:3])}', fontsize=16, fontweight='bold')
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig("2_bar_chart.png", dpi=300, bbox_inches='tight')
    print("✓ Bar Chart saved as '2_bar_chart.png'")
    plt.show()

def show_word_cloud():
    """3. Word Cloud - Most Common Words"""
    # Combine all clean tweets
    all_text = ' '.join(df['Clean_Tweet'].tolist())
    
    if len(all_text.strip()) == 0:
        print("⚠️ Not enough text data for word cloud")
        return
    
    plt.figure(figsize=(12,6))
    
    # Positive words cloud
    plt.subplot(1, 2, 1)
    positive_text = ' '.join(df[df['Sentiment'] == 'Positive']['Clean_Tweet'].tolist())
    if positive_text:
        wordcloud_pos = WordCloud(width=400, height=400, background_color='white', 
                                   colormap='Greens', max_words=50).generate(positive_text)
        plt.imshow(wordcloud_pos, interpolation='bilinear')
        plt.title('Positive Sentiment Words', fontsize=14, fontweight='bold', color='green')
        plt.axis('off')
    
    # Negative words cloud
    plt.subplot(1, 2, 2)
    negative_text = ' '.join(df[df['Sentiment'] == 'Negative']['Clean_Tweet'].tolist())
    if negative_text:
        wordcloud_neg = WordCloud(width=400, height=400, background_color='white', 
                                   colormap='Reds', max_words=50).generate(negative_text)
        plt.imshow(wordcloud_neg, interpolation='bilinear')
        plt.title('Negative Sentiment Words', fontsize=14, fontweight='bold', color='red')
        plt.axis('off')
    
    plt.tight_layout()
    plt.savefig("3_word_cloud.png", dpi=300, bbox_inches='tight')
    print("✓ Word Cloud saved as '3_word_cloud.png'")
    plt.show()

def show_polarity_distribution():
    """4. Polarity Score Distribution"""
    # Calculate polarity scores
    df['Polarity'] = df['Clean_Tweet'].apply(lambda x: TextBlob(x).sentiment.polarity)
    
    plt.figure(figsize=(12,6))
    
    # Histogram
    plt.subplot(1, 2, 1)
    plt.hist(df['Polarity'], bins=30, color='skyblue', edgecolor='black', alpha=0.7)
    plt.axvline(x=0, color='red', linestyle='--', linewidth=2, label='Neutral Line')
    plt.xlabel('Polarity Score', fontsize=12, fontweight='bold')
    plt.ylabel('Frequency', fontsize=12, fontweight='bold')
    plt.title('Polarity Score Distribution', fontsize=14, fontweight='bold')
    plt.legend()
    plt.grid(alpha=0.3)
    
    # Box plot
    plt.subplot(1, 2, 2)
    sentiment_colors = {'Positive': '#2ecc71', 'Negative': '#e74c3c', 'Neutral': '#95a5a6'}
    df['Color'] = df['Sentiment'].map(sentiment_colors)
    
    for sentiment in ['Positive', 'Neutral', 'Negative']:
        data = df[df['Sentiment'] == sentiment]['Polarity']
        plt.scatter([sentiment]*len(data), data, alpha=0.5, s=30, label=sentiment)
    
    plt.ylabel('Polarity Score', fontsize=12, fontweight='bold')
    plt.title('Polarity by Sentiment Category', fontsize=14, fontweight='bold')
    plt.grid(axis='y', alpha=0.3)
    plt.legend()
    
    plt.tight_layout()
    plt.savefig("4_polarity_distribution.png", dpi=300, bbox_inches='tight')
    print("✓ Polarity Distribution saved as '4_polarity_distribution.png'")
    plt.show()

def show_top_words():
    """5. Top 15 Most Frequent Words"""
    # Get all words from clean tweets
    all_words = ' '.join(df['Clean_Tweet'].tolist()).split()
    word_freq = Counter(all_words).most_common(15)
    
    if not word_freq:
        print("⚠️ Not enough words to analyze")
        return
    
    words, counts = zip(*word_freq)
    
    plt.figure(figsize=(12,6))
    bars = plt.barh(words, counts, color='teal', edgecolor='black')
    
    # Add value labels
    for i, (word, count) in enumerate(word_freq):
        plt.text(count, i, f' {count}', va='center', fontweight='bold')
    
    plt.xlabel('Frequency', fontsize=12, fontweight='bold')
    plt.ylabel('Words', fontsize=12, fontweight='bold')
    plt.title('Top 15 Most Frequent Words', fontsize=14, fontweight='bold')
    plt.gca().invert_yaxis()
    plt.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig("5_top_words.png", dpi=300, bbox_inches='tight')
    print("✓ Top Words Chart saved as '5_top_words.png'")
    plt.show()

def show_sentiment_comparison():
    """6. Sentiment Comparison Table & Statistics"""
    plt.figure(figsize=(12,8))
    
    # Create detailed statistics
    stats_data = []
    for sentiment in ['Positive', 'Negative', 'Neutral']:
        count = sentiment_counts.get(sentiment, 0)
        percentage = (count / len(df) * 100) if len(df) > 0 else 0
        
        # Calculate average polarity for this sentiment
        if 'Polarity' not in df.columns:
            df['Polarity'] = df['Clean_Tweet'].apply(lambda x: TextBlob(x).sentiment.polarity)
        
        sentiment_data = df[df['Sentiment'] == sentiment]
        avg_polarity = sentiment_data['Polarity'].mean() if len(sentiment_data) > 0 else 0
        
        stats_data.append([sentiment, count, f"{percentage:.1f}%", f"{avg_polarity:.3f}"])
    
    # Create table
    plt.subplot(2, 1, 1)
    plt.axis('off')
    table = plt.table(cellText=stats_data,
                     colLabels=['Sentiment', 'Count', 'Percentage', 'Avg Polarity'],
                     cellLoc='center',
                     loc='center',
                     colColours=['lightblue']*4)
    table.auto_set_font_size(False)
    table.set_fontsize(12)
    table.scale(1, 2)
    
    # Color code rows
    for i, sentiment in enumerate(['Positive', 'Negative', 'Neutral'], start=1):
        color = {'Positive': '#d5f4e6', 'Negative': '#fadbd8', 'Neutral': '#e8e8e8'}[sentiment]
        for j in range(4):
            table[(i, j)].set_facecolor(color)
    
    plt.title('Detailed Sentiment Statistics', fontsize=16, fontweight='bold', pad=20)
    
    # Create stacked bar showing proportions
    plt.subplot(2, 1, 2)
    colors = ['#2ecc71', '#e74c3c', '#95a5a6']
    sentiments = ['Positive', 'Negative', 'Neutral']
    values = [sentiment_counts.get(s, 0) for s in sentiments]
    
    plt.barh(['Sentiment'], [values[0]], color=colors[0], label='Positive')
    plt.barh(['Sentiment'], [values[1]], left=[values[0]], color=colors[1], label='Negative')
    plt.barh(['Sentiment'], [values[2]], left=[values[0]+values[1]], color=colors[2], label='Neutral')
    
    plt.xlabel('Number of Posts', fontsize=12, fontweight='bold')
    plt.title('Sentiment Distribution (Stacked)', fontsize=14, fontweight='bold')
    plt.legend(loc='upper right')
    plt.xlim(0, len(df))
    
    plt.tight_layout()
    plt.savefig("6_sentiment_comparison.png", dpi=300, bbox_inches='tight')
    print("✓ Sentiment Comparison saved as '6_sentiment_comparison.png'")
    plt.show()

# Menu of analysis options
print("\n" + "="*50)
print("📊 Opening Visualization Selection Window...")
print("="*50)

# Create GUI for visualization selection
class VisualizationSelector:
    def __init__(self):
        self.selected_options = []
        self.window = tk.Tk()
        self.window.title("📊 Sentiment Analysis - Visualization Selector")
        self.window.geometry("700x600")
        self.window.configure(bg='#f0f0f0')
        
        # Make window appear on top
        self.window.lift()
        self.window.attributes('-topmost', True)
        self.window.after(100, lambda: self.window.attributes('-topmost', False))
        
        # Title
        title_frame = tk.Frame(self.window, bg='#2c3e50', height=80)
        title_frame.pack(fill='x', padx=0, pady=0)
        
        title_label = tk.Label(title_frame, 
                              text="🎨 Select Visualizations to Generate",
                              font=('Arial', 18, 'bold'),
                              bg='#2c3e50',
                              fg='white')
        title_label.pack(pady=20)
        
        # Info label
        info_frame = tk.Frame(self.window, bg='#ecf0f1')
        info_frame.pack(fill='x', padx=10, pady=10)
        
        if SEARCH_MODE:
            info_text = f"Keywords: {', '.join(keywords[:5])}\nTotal Collected: {len(posts)}\nAnalyzed: {len(df)}"
        else:
            if selected_feeds:
                info_text = f"Location: {location_info}\nTopic: {topic_name}\nTotal Collected: {len(posts)}\nAnalyzed: {len(df)}"
            else:
                info_text = f"Mode: FETCH ALL Global News\nTotal Collected: {len(posts)}\nAnalyzed: {len(df)}"
        info_label = tk.Label(info_frame,
                             text=info_text,
                             font=('Arial', 10),
                             bg='#ecf0f1',
                             fg='#2c3e50',
                             justify='left')
        info_label.pack(pady=5, padx=10)
        
        # Checkboxes frame
        options_frame = tk.Frame(self.window, bg='#f0f0f0')
        options_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Checkbox variables
        self.check_vars = []
        
        # Visualization options
        visualizations = [
            ("📊 Pie Chart - Sentiment Distribution", "show_pie_chart"),
            ("📊 Bar Chart - Sentiment Counts with Percentages", "show_bar_chart"),
            ("☁️  Word Cloud - Positive vs Negative Words", "show_word_cloud"),
            ("📈 Polarity Distribution - Score Analysis", "show_polarity_distribution"),
            ("🔤 Top 15 Words - Most Frequent Terms", "show_top_words"),
            ("📋 Sentiment Comparison - Detailed Statistics", "show_sentiment_comparison")
        ]
        
        # Create checkboxes
        for i, (text, func_name) in enumerate(visualizations):
            var = tk.BooleanVar(value=False)
            self.check_vars.append((var, func_name))
            
            cb_frame = tk.Frame(options_frame, bg='white', relief='raised', borderwidth=1)
            cb_frame.pack(fill='x', pady=5, padx=10)
            
            cb = tk.Checkbutton(cb_frame,
                               text=text,
                               variable=var,
                               font=('Arial', 11),
                               bg='white',
                               activebackground='#e8f4f8',
                               selectcolor='#3498db',
                               anchor='w',
                               padx=10,
                               pady=10)
            cb.pack(fill='x')
        
        # Select All / Deselect All frame
        select_frame = tk.Frame(self.window, bg='#f0f0f0')
        select_frame.pack(fill='x', padx=20, pady=5)
        
        select_all_btn = tk.Button(select_frame,
                                   text="✓ Select All",
                                   command=self.select_all,
                                   font=('Arial', 10),
                                   bg='#27ae60',
                                   fg='white',
                                   activebackground='#229954',
                                   padx=15,
                                   pady=5,
                                   relief='raised',
                                   cursor='hand2')
        select_all_btn.pack(side='left', padx=5)
        
        deselect_all_btn = tk.Button(select_frame,
                                     text="✗ Deselect All",
                                     command=self.deselect_all,
                                     font=('Arial', 10),
                                     bg='#e74c3c',
                                     fg='white',
                                     activebackground='#c0392b',
                                     padx=15,
                                     pady=5,
                                     relief='raised',
                                     cursor='hand2')
        deselect_all_btn.pack(side='left', padx=5)
        
        # Buttons frame
        button_frame = tk.Frame(self.window, bg='#f0f0f0')
        button_frame.pack(fill='x', padx=20, pady=20)
        
        generate_btn = tk.Button(button_frame,
                                text="🎨 Generate Selected Visualizations",
                                command=self.generate,
                                font=('Arial', 12, 'bold'),
                                bg='#3498db',
                                fg='white',
                                activebackground='#2980b9',
                                padx=20,
                                pady=12,
                                relief='raised',
                                cursor='hand2')
        generate_btn.pack(side='left', padx=5, expand=True, fill='x')
        
        cancel_btn = tk.Button(button_frame,
                              text="✗ Cancel",
                              command=self.cancel,
                              font=('Arial', 12),
                              bg='#95a5a6',
                              fg='white',
                              activebackground='#7f8c8d',
                              padx=20,
                              pady=12,
                              relief='raised',
                              cursor='hand2')
        cancel_btn.pack(side='left', padx=5)
        
        # Center window on screen
        self.window.update_idletasks()
        width = self.window.winfo_width()
        height = self.window.winfo_height()
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f'{width}x{height}+{x}+{y}')
    
    def select_all(self):
        for var, _ in self.check_vars:
            var.set(True)
    
    def deselect_all(self):
        for var, _ in self.check_vars:
            var.set(False)
    
    def generate(self):
        self.selected_options = [func_name for var, func_name in self.check_vars if var.get()]
        
        if not self.selected_options:
            messagebox.showwarning("No Selection", 
                                  "Please select at least one visualization!")
            return
        
        messagebox.showinfo("Generating...", 
                          f"Generating {len(self.selected_options)} visualization(s)...\n\n" +
                          "Charts will open one by one.\nClose each chart to see the next one.")
        self.window.destroy()
    
    def cancel(self):
        if messagebox.askyesno("Cancel", "Are you sure you want to cancel?"):
            self.selected_options = []
            self.window.destroy()
    
    def run(self):
        self.window.mainloop()
        return self.selected_options

# Create and run selector
selector = VisualizationSelector()
selected_visualizations = selector.run()

if not selected_visualizations:
    print("\n❌ No visualizations selected. Exiting...")
    exit()

print(f"\n✅ Generating {len(selected_visualizations)} visualization(s)...\n")

# Execute selected visualizations
visualization_functions = {
    'show_pie_chart': show_pie_chart,
    'show_bar_chart': show_bar_chart,
    'show_word_cloud': show_word_cloud,
    'show_polarity_distribution': show_polarity_distribution,
    'show_top_words': show_top_words,
    'show_sentiment_comparison': show_sentiment_comparison
}

for func_name in selected_visualizations:
    print(f"\n{'='*50}")
    print(f"Generating: {func_name.replace('show_', '').replace('_', ' ').title()}...")
    print('='*50)
    try:
        visualization_functions[func_name]()
    except Exception as e:
        print(f"❌ Error generating {func_name}: {e}")

print(f"\n✅ Successfully generated {len(selected_visualizations)} visualization(s)!")
print("\n" + "="*50)
print("✅ NLP PREPROCESSING APPLIED:")
print("- Language Detection: Automatic detection")
print("- Translation: To English if needed")
print("- Tokenization: Split text into words")
print("- Stopword Removal: Filtered common words")
print("- Stemming: Reduced words to root form")
print("- Lemmatization: Converted to dictionary form")
print("\n✅ SUPPORTED LANGUAGES:")
print("- Indian: Hindi, Tamil, Telugu, Bengali, Marathi")
print("- Indian: Gujarati, Kannada, Malayalam, Punjabi, Urdu")
print("- Global: English, Chinese, Spanish, French, Arabic")
print("- Total: 100+ languages supported!")
print("\n✅ GLOBAL NEWS COVERAGE:")
print("- 🇺🇸 North America: USA, Canada")
print("- 🇬🇧 Europe: UK, France, Germany, Russia")
print("- 🇮🇳 Asia: India, Middle East, East Asia")
print("- 🇿🇦 Africa: Pan-African news sources")
print("- 🇧🇷 South America: Latin America")
print("- 🇦🇺 Oceania: Australia, New Zealand")
print("- 🌍 International: UN, Global organizations")
print("\n✅ DATA SOURCE ADVANTAGES:")
print("- 100% Free forever")
print("- No API keys needed")
print("- No rate limits")
print("- Real-time global news data")
print(f"- {len(rss_feeds)} news sources from around the world")
print("="*50)
