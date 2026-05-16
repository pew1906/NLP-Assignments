import nltk
from nltk import word_tokenize, pos_tag
from nltk.chunk import RegexpParser

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger')
nltk.download('averaged_perceptron_tagger_eng')

sentence = "The quick brown fox jumps very quickly over the lazy dog"

tokens = word_tokenize(sentence)
print(tokens)

pos_tags = pos_tag(tokens)
print(pos_tags)

grammar = r"""
NP: {<DT>?<JJ>*<NN>}        # Noun Phrase
VP: {<VB.*><RB.?>*}         # Verb Phrase
ADJP: {<RB>?<JJ>*}          # Adjective Phrase
ADVP: {<RB>+}               # Adverb Phrase
"""

chunk_parser = RegexpParser(grammar)
chunk_tree = chunk_parser.parse(pos_tags)

print(chunk_tree)

print(chunk_tree)