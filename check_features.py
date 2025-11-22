import joblib

# Load the vectorizer
vectorizer = joblib.load("vectorizer.pkl")

# Check the number of features
print("Number of features in vectorizer:", len(vectorizer.get_feature_names_out()))
