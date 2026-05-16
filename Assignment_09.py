import spacy

nlp = spacy.load("en_core_web_sm")

text = """
Sachin Tendulkar was born in Mumbai and played cricket for India.
Microsoft Corporation is located in the United States.
"""

doc = nlp(text)

print("Named Entities")

for ent in doc.ents:
    print(ent.text, ent.label_)