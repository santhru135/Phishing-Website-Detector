from sklearn.feature_extraction.text import TfidfVectorizer
import joblib

# Initialize and fit the vectorizer
vectorizer = TfidfVectorizer()
vectorizer.fit(['sample text data'])  # Fit on your training data

# Save the vectorizer
joblib.dump(vectorizer, 'vectorizer.pkl')
