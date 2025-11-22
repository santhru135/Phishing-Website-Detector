# 🛡️ Phishing URL Detection System

A machine learning–powered Flask web application that detects whether a URL is **Phishing** or **Legitimate**.
The system uses **TF-IDF vectorization** combined with handcrafted numerical features (URL length, dot count, special characters) to analyze suspicious URLs and predict threats in real time.

---

## 🚀 Features

* 🔍 Real-time phishing URL detection
* 🤖 ML model trained on URL datasets
* 🧠 TF-IDF vectorization + feature engineering
* 🌐 Clean Flask-based web interface
* 📊 Debug logs for feature visualization
* ⚡ Lightweight, fast, and beginner-friendly

---

## 📁 Project Structure

```
phishing-detector/
│── app.py
│── phishing_model.pkl
│── vectorizer.pkl
│── requirements.txt
│── templates/
│     ├── login.html
│     ├── test_url.html
│     └── test_result.html
└── static/
      └── style.css  (optional)
```

---

## ⚙️ How It Works

1. User enters a URL
2. URL is cleaned, lowered, and preprocessed
3. TF-IDF converts the URL into numerical vectors
4. Extra features are extracted:

   * URL length
   * Number of dots (.)
   * Special characters (@ - _ ? = &)
5. TF-IDF + numeric features combined into a single vector
6. Model predicts → **Phishing** or **Legitimate**
7. Result displayed via the Flask interface

---

## ▶️ Getting Started

### **1. Install dependencies**

```
pip install -r requirements.txt
```

### **2. Start the Flask server**

```
python app.py
```

### **3. Open your browser**

```
http://localhost:5000/
```

---

## 🧠 Machine Learning Model

* Built using **scikit-learn**
* Input data transformed using **TF-IDF vectorizer**
* Can work with Logistic Regression, SVM, RandomForest, etc.
* Model stored as `.pkl` using Joblib

---

## 🛠️ Tech Stack

* **Python 3**
* **Flask**
* **Scikit-learn**
* **NumPy**
* **HTML/CSS (Jinja Templates)**

---

## 📌 Use Cases

* Security awareness tools
* Email phishing detection demo
* Browser extension backend
* Academic ML/AI projects
* Real-time phishing link analysis

---

## 🤝 Contributing

Contributions, pull requests, and feature suggestions are welcome!
If you encounter issues or want to enhance the project, feel free to open a GitHub issue.