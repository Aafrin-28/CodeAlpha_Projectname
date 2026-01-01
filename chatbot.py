import nltk
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')

patterns_responses = {
    "hi": "Hello! How can I help you today?",
    "hello": "Hi there! How can I assist you?",
    "what is your name": "I am ChatBotAlpha, your assistant.",
    "how are you": "I am good! How are you?",
    "bye": "Goodbye! Have a nice day."
}

def get_response(user_input):
    all_patterns = list(patterns_responses.keys())
    all_patterns.append(user_input)

    vectorizer = CountVectorizer().fit_transform(all_patterns)
    vectors = vectorizer.toarray()

    cosine_matrix = cosine_similarity(vectors)
    similarity_scores = cosine_matrix[-1][:-1]  # last input vs all patterns

    index = np.argmax(similarity_scores)
    response = patterns_responses[all_patterns[index]]
    return response
