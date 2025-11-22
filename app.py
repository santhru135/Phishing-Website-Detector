from flask import Flask, render_template, request, redirect, url_for
import joblib
import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

app = Flask(__name__)

# Load the pre-trained model and vectorizer
model = joblib.load('phishing_model.pkl')
vectorizer = joblib.load('vectorizer.pkl')

def preprocess_url(url):
    """Preprocess the URL to ensure proper formatting."""
    url = url.lower().strip()
    url = re.sub(r"https?://", "", url)  # Remove 'http://' or 'https://'
    url = re.sub(r"/$", "", url)  # Remove trailing '/'
    return url

def extract_features(url):
    """Extracts useful numerical features from the URL."""
    url_length = len(url)
    num_dots = url.count('.')
    num_special_chars = sum(url.count(c) for c in ['@', '-', '_', '?', '=', '&'])
    return [url_length, num_dots, num_special_chars]

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    return redirect(url_for('test_url'))

@app.route('/test-url', methods=['GET', 'POST'])
def test_url():
    if request.method == 'POST':
        url = request.form['url']
        
        # Preprocess and extract features
        processed_url = preprocess_url(url)
        additional_features = extract_features(processed_url)

        # Convert URL into a vector using TF-IDF
        url_vector = vectorizer.transform([processed_url]).toarray()

        # Debugging prints
        print("\n🔹 Debugging Information 🔹")
        print(f"Processed URL: {processed_url}")
        print(f"Extracted numerical features: {additional_features}")
        print(f"TF-IDF Feature Shape: {url_vector.shape}")

        # Combine TF-IDF features with numerical features
        combined_features = np.hstack((url_vector, np.array([additional_features])))

        # Ensure feature size matches model expectations
        expected_features = model.n_features_in_
        if combined_features.shape[1] > expected_features:
            combined_features = combined_features[:, :expected_features]  # Trim extra features
        elif combined_features.shape[1] < expected_features:
            missing_features = expected_features - combined_features.shape[1]
            combined_features = np.pad(combined_features, ((0, 0), (0, missing_features)), mode='constant')

        print(f"Final feature shape: {combined_features.shape}")

        # Model Prediction
        result = model.predict(combined_features)

        # Print prediction probabilities if available
        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(combined_features)
            print(f"Prediction Probabilities: {probabilities}")

        # Show raw model output
        print(f"Model Raw Output: {result}")

        prediction = "Phishing" if result[0] == 1 else "Legitimate"

        return render_template('test_result.html', result=prediction)

    return render_template('test_url.html')

if __name__ == "__main__":
    app.run(debug=True)