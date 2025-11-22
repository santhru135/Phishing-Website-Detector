import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load the dataset
data = pd.read_csv('phishing.csv')

# Prepare features and labels
X = data[['url_length', 'https', 'num_dots']]  # Example features
y = data['label']  # Target label

# Normalize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Train the model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save the model and scaler to disk
joblib.dump(model, 'model.pkl')
joblib.dump(scaler, 'scaler.pkl')

# Print accuracy
print(f"Model accuracy: {model.score(X_test, y_test)}")
