import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from preprocess import preprocess_text

# Load the FAQ dataset
faq_data = pd.read_csv("faq.csv")

# Preprocess all questions
faq_data["Processed_Question"] = faq_data["Question"].apply(preprocess_text)

# Convert questions into TF-IDF vectors
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(faq_data["Processed_Question"])


def get_answer(user_question):
    # Preprocess the user's question
    processed_question = preprocess_text(user_question)

    # Convert the user's question into a TF-IDF vector
    user_vector = vectorizer.transform([processed_question])

    # Calculate similarity
    similarity_scores = cosine_similarity(user_vector, tfidf_matrix)

    # Get the most similar question
    best_match = similarity_scores.argmax()
    score = similarity_scores[0][best_match]

    # Return answer if similarity is good enough
    if score > 0.30:
        return faq_data.iloc[best_match]["Answer"]
    else:
        return "Sorry, I couldn't find a matching answer."