import spacy
nlp = spacy.load("en_core_web_sm")
doc = nlp("This is done using SpaCy!!")
print([token.text for token in doc])
