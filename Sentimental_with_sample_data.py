import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
from textblob import TextBlob
import matplotlib.pyplot as plt

sample_tweets = [
    "Narendra Modi is doing great work for India! #BJP #ModiGovernment",
    "Rahul Gandhi speaks for the common people. Congress is the hope! #RahulGandhi",
    "Disappointed with the current BJP policies. We need change.",
    "Arvind Kejriwal's AAP has transformed Delhi schools and healthcare.",
    "Modi government's economic reforms are impressive! India is growing.",
    "Congress party has failed the nation. Time for new leadership.",
    "AAP's governance in Delhi is a model for other states.",
    "BJP's policies are hurting farmers. This is unacceptable!",
    "Rahul Gandhi lacks leadership skills. Congress needs better leaders.",
    "Modi's foreign policy has elevated India's global standing!",
    "Kejriwal is focused on education and health. Real development!",
    "BJP government is corrupt! We demand accountability.",
    "Congress will restore secularism and unity in India.",
    "AAP is the only party working for common people.",
    "Modi has strengthened national security significantly.",
    "Rahul Gandhi connects well with youth. Fresh perspective!",
    "BJP's divisive politics is destroying social harmony.",
    "Kejriwal's promises are empty. Delhi infrastructure is poor.",
    "Congress economic policies will help the poor.",
    "Modi's leadership during COVID was commendable!",
    "BJP focuses only on elections, not governance.",
    "AAP needs to expand beyond Delhi. Good governance model.",
    "Rahul Gandhi's recent speeches show maturity and vision.",
    "Modi government's demonetization was a disaster for economy.",
    "Congress is the only party with inclusive vision for India.",
    "Kejriwal should focus on reducing pollution in Delhi.",
    "BJP has delivered on infrastructure development promises.",
    "AAP's free electricity scheme is revolutionary!",
    "Modi brings positive change to India. Strong leader!",
    "Congress will bring back employment opportunities for youth.",
]

df = pd.DataFrame(sample_tweets, columns=["Tweet"])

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
