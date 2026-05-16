import nltk
import re
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

text = """
Natural Language Processing is a field of Artificial Intelligence.
It helps computers understand human language efficiently.
"""

sentence_tokens = sent_tokenize(text)

print("Sentence Tokenization")
print(sentence_tokens)

word_tokens = word_tokenize(text)

print("Word Tokenization")
print(word_tokens)

text_lower = text.lower()

print("Lowercase Text")
print(text_lower)

clean_text = re.sub(r'[^a-zA-Z\\s]', '', text_lower)

print("Cleaned Text")
print(clean_text)

tokens = word_tokenize(clean_text)

stop_words = set(stopwords.words('english'))

filtered_words = [word for word in tokens if word not in stop_words]

print("Stop Word Removal")
print(filtered_words)

stemmer = PorterStemmer()

stemmed_words = [stemmer.stem(word) for word in filtered_words]

print("Stemming")
print(stemmed_words)

lemmatizer = WordNetLemmatizer()

lemmatized_words = [lemmatizer.lemmatize(word) for word in filtered_words]

print("Lemmatization")
print(lemmatized_words)

regex_tokens = re.findall(r'\\b\\w+\\b', text.lower())

print("Regex Tokenization")
print(regex_tokens)