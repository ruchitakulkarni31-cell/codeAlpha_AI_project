from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

questions = [
    "what is ai",
    "what is machine learning",
    "what is python",
    "what is flask"
]

answers = [
    "AI means machines that act intelligently.",
    "Machine learning is a part of AI.",
    "Python is a programming language.",
    "Flask is a web framework in Python."
]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

def chatbot(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)
    index = similarity.argmax()
    return answers[index]

while True:
    user = input("You: ")
    print("Bot:", chatbot(user))