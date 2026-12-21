
# Day 15 – NLP Text Preprocessing

## Topics Covered

- Introduction to Natural Language Processing (NLP)
- Text Preprocessing
- Tokenization
- Word Tokenization
- Stopword Removal
- Stemming
- Porter Stemmer
- Lemmatization
- WordNet Lemmatizer
- Stemming vs Lemmatization

## 1. What is NLP?

Natural Language Processing (NLP) is a field of
Artificial Intelligence that helps computers process,
understand and work with human language.

Applications:
- Chatbots
- Sentiment Analysis
- Machine Translation
- Spam Detection
- Text Classification
- Search Engines

## 2. What is Text Preprocessing?

Text preprocessing is the process of cleaning and
transforming raw text into a format suitable for
Machine Learning and NLP applications.

It helps prepare text before further analysis.

## 3. Tokenization

Tokenization is the process of splitting text into
smaller units called tokens.

Tokens can be:
- Words
- Sentences
- Subwords

Example:

Input:
"Machine Learning is interesting."

Word Tokens:
["Machine", "Learning", "is", "interesting", "."]

NLTK Function:
word_tokenize()

## 4. Stopword Removal

Stopwords are common words that may not provide
useful information for a particular NLP task.

Examples:
- is
- the
- are
- and
- in
- a

Stopword removal reduces unnecessary words in text.

NLTK provides a stopword list through:

stopwords.words("english")

Note: Stopwords should not always be removed.
Words such as "not" can be important in sentiment analysis.

## 5. Stemming

Stemming is the process of removing prefixes or
suffixes from words to obtain a root-like form.

Examples:

- playing → play
- studies → studi
- running → run

Stemming may produce words that are not valid
dictionary words.

NLTK provides PorterStemmer for stemming.

## 6. Lemmatization

Lemmatization converts a word into its meaningful
dictionary base form, called a lemma.

Examples:

- cars → car
- running → run (verb)
- studies → study

Lemmatization considers vocabulary and grammatical
information such as the part of speech.

NLTK provides WordNetLemmatizer for lemmatization.

## 7. Stemming vs Lemmatization

| Stemming | Lemmatization |
|---|---|
| Removes word endings | Finds dictionary base forms |
| Uses rule-based methods | Uses vocabulary and linguistic information |
| Can produce invalid words | Produces meaningful base forms |
| Usually faster | Usually more linguistically informed |

## 8. Practical Implementation

Processed sample English text using Python and NLTK.

### Workflow

1. Provide sample text.
2. Convert text to lowercase.
3. Tokenize the text into words.
4. Remove punctuation.
5. Remove stopwords.
6. Apply Porter Stemming.
7. Apply noun lemmatization.
8. Apply verb lemmatization.
9. Compare stemming and lemmatization results.

## 9. Important NLTK Functions

- word_tokenize(): Splits text into tokens.
- stopwords.words(): Provides common stopwords.
- PorterStemmer(): Performs stemming.
- WordNetLemmatizer(): Performs lemmatization.
- lemmatize(): Converts a word into its base form.

## Key Takeaways

- NLP helps computers process human language.
- Tokenization splits text into smaller units.
- Stopword removal filters selected common words.
- Stemming removes word endings to obtain root-like forms.
- Lemmatization finds meaningful dictionary base forms.
- Text preprocessing is an important step in many NLP tasks.

## Tools & Libraries

- Python
- NLTK (Natural Language Toolkit)
