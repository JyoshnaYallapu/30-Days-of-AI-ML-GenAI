
# Day 15 - NLP Text Preprocessing

import nltk

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Download required NLTK resources
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)

# 1. Sample text
text = """
The students are studying different subjects.
They were running experiments and working on projects.
The cats are playing while the teachers are teaching.
"""

print("ORIGINAL TEXT:")
print(text)

# 2. Tokenization
tokens = word_tokenize(text.lower())

print("\nTOKENIZATION:")
print(tokens)

# Keep only words and remove punctuation
words = [word for word in tokens if word.isalpha()]

print("\nWORDS WITHOUT PUNCTUATION:")
print(words)

# 3. Stopword Removal
stop_words = set(stopwords.words("english"))

filtered_words = [
    word for word in words
    if word not in stop_words
]

print("\nAFTER STOPWORD REMOVAL:")
print(filtered_words)

# 4. Stemming
stemmer = PorterStemmer()

stemmed_words = [
    stemmer.stem(word)
    for word in filtered_words
]

print("\nAFTER STEMMING:")
print(stemmed_words)

# 5. Lemmatization
lemmatizer = WordNetLemmatizer()

# Default noun lemmatization
noun_lemmas = [
    lemmatizer.lemmatize(word)
    for word in filtered_words
]

# Verb lemmatization
verb_lemmas = [
    lemmatizer.lemmatize(word, pos="v")
    for word in filtered_words
]

print("\nAFTER NOUN LEMMATIZATION:")
print(noun_lemmas)

print("\nAFTER VERB LEMMATIZATION:")
print(verb_lemmas)

# 6. Compare stemming and lemmatization
print("\nWORD COMPARISON:")

for word in filtered_words:
    stem = stemmer.stem(word)
    lemma = lemmatizer.lemmatize(word)

    print(f"{word:12} -> Stem: {stem:10} | Lemma: {lemma}")
