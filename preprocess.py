import string
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

stop_words = set(stopwords.words("english"))

def preprocess_text(text):
    # Convert to lowercase
    text = text.lower()

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Split sentence into words
    words = word_tokenize(text)

    # Remove common words like "is", "the", "a"
    words = [word for word in words if word not in stop_words]

    # Join the words back into a sentence
    return " ".join(words)