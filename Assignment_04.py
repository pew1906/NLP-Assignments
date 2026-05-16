!pip install nltk spacy

!python -m spacy download en_core_web_sm

import nltk
import spacy
from nltk.tokenize import word_tokenize
from nltk.tag import RegexpTagger

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger')
nltk.download('averaged_perceptron_tagger_eng')

sentence = "The quick brown fox jumps over the lazy dog while running quickly."

tokens = word_tokenize(sentence)

print("Tokens:")
print(tokens)

patterns = [
    (r'.*ing$', 'VBG'),   
    (r'.*ed$', 'VBD'),    
    (r'.*ly$', 'RB'),  
    (r'.*s$', 'NNS'),     
    (r'.*', 'NN')         
]

regex_tagger = RegexpTagger(patterns)

regex_tags = regex_tagger.tag(tokens)

print("Regex PoS Tags:")
print(regex_tags)

nltk_tags = nltk.pos_tag(tokens)

print("NLTK PoS Tags:")
print(nltk_tags)

nlp = spacy.load("en_core_web_sm")

doc = nlp(sentence)

spacy_tags = []

for token in doc:
    spacy_tags.append((token.text, token.pos_))

print("SpaCy PoS Tags:")
print(spacy_tags)

print("Regex Tagger Output:")
print(regex_tags)

print("\nNLTK Tagger Output:")
print(nltk_tags)

print("\nSpaCy Tagger Output:")
print(spacy_tags)