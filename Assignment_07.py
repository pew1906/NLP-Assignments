from textblob import TextBlob
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk

nltk.download('vader_lexicon')

text = "The movie was absolutely amazing and the acting was very good."

words = text.split()

print("Single Word Sentiment")

for word in words:
    polarity = TextBlob(word).sentiment.polarity
    print(word, polarity)

print("Multi Word Sentiment")

phrases = [
    "absolutely amazing",
    "very good",
    "not bad"
]

for phrase in phrases:
    polarity = TextBlob(phrase).sentiment.polarity
    print(phrase, polarity)

sia = SentimentIntensityAnalyzer()

result = sia.polarity_scores(text)

print("Polarity Based Sentiment")
print(result)