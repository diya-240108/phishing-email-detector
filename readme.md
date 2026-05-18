# 🛡️ Phishing Email Detection System

A Machine Learning based cybersecurity project that detects phishing/spam messages using Scikit-learn, TF-IDF Vectorization, and Logistic Regression.

The system analyzes textual content and suspicious URLs to classify messages as:

- ✅ Safe
- ⚠️ Phishing/Spam

---

# 📌 Features

- Machine Learning based phishing detection
- TF-IDF text feature extraction
- URL analysis for suspicious links
- Real-time prediction using Streamlit
- Accuracy and confusion matrix evaluation
- Interactive web interface

---

# 🧠 Technologies Used

- Python
- Scikit-learn
- Pandas
- NumPy
- Streamlit
- TF-IDF Vectorizer
- Logistic Regression

---

# 📂 Project Structure

```text
phishing-email-detector/

├── dataset/
│   └── emails.csv
│
├── model/
│   ├── phishing_model.pkl
│   └── vectorizer.pkl
│
├── app.py
├── train_model.py
├── requirements.txt
└── README.md
```

---

# ⚙️ How It Works

1. Dataset is loaded and preprocessed
2. Text is cleaned and normalized
3. TF-IDF converts text into numerical features
4. Logistic Regression model is trained
5. Messages are classified as:
   - Safe
   - Phishing/Spam
6. Suspicious URLs are detected

---

# 📊 Model Performance

## Accuracy

95.34%

## Confusion Matrix

```text
[[962   3]
 [ 49 101]]
```

---

# 🚀 How to Run

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Train the Model

```bash
python train_model.py
```

## Run Streamlit App

```bash
streamlit run app.py
```

---

# 🖥️ Sample Outputs

## Safe Message Detection

Input:

```text
Hey bro, are we meeting tomorrow?
```

Output:

```text
✅ Safe Message
```

---

## Phishing Detection

Input:

```text
Congratulations! You won a free iPhone. Click now.
```

Output:

```text
⚠️ Phishing/Spam Message Detected
```

---

# 🔐 Cybersecurity Features

- Spam keyword detection
- Suspicious URL detection
- Machine Learning classification
- Real-time message analysis

---

# 📸 Screenshots
# 🛡️ Phishing Email Detection System

A Machine Learning based cybersecurity project that detects phishing/spam messages using Scikit-learn, TF-IDF Vectorization, and Logistic Regression.

The system analyzes textual content and suspicious URLs to classify messages as:

- ✅ Safe
- ⚠️ Phishing/Spam

---

# 📌 Features

- Machine Learning based phishing detection
- TF-IDF text feature extraction
- URL analysis for suspicious links
- Real-time prediction using Streamlit
- Accuracy and confusion matrix evaluation
- Interactive web interface

---

# 🧠 Technologies Used

- Python
- Scikit-learn
- Pandas
- NumPy
- Streamlit
- TF-IDF Vectorizer
- Logistic Regression

---

# 📂 Project Structure

```text
phishing-email-detector/

├── dataset/
│   └── emails.csv
│
├── model/
│   ├── phishing_model.pkl
│   └── vectorizer.pkl
│
├── app.py
├── train_model.py
├── requirements.txt
└── README.md
```

---

# ⚙️ How It Works

1. Dataset is loaded and preprocessed
2. Text is cleaned and normalized
3. TF-IDF converts text into numerical features
4. Logistic Regression model is trained
5. Messages are classified as:
   - Safe
   - Phishing/Spam
6. Suspicious URLs are detected

---

# 📊 Model Performance

## Accuracy

95.34%

## Confusion Matrix

```text
[[962   3]
 [ 49 101]]
```

---

# 🚀 How to Run

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Train the Model

```bash
python train_model.py
```

## Run Streamlit App

```bash
streamlit run app.py
```

---

# 🖥️ Sample Outputs

## Safe Message Detection

Input:

```text
Hey bro, are we meeting tomorrow?
```

Output:

```text
✅ Safe Message
```

---

## Phishing Detection

Input:

```text
Congratulations! You won a free iPhone. Click now.
```

Output:

```text
⚠️ Phishing/Spam Message Detected
```

---

# 🔐 Cybersecurity Features

- Spam keyword detection
- Suspicious URL detection
- Machine Learning classification
- Real-time message analysis

---

# 📸 Screenshots

## Main Interface

![UI](screenshots/ui.png)

---

## Safe Message Detection

![Safe](screenshots/safe.png)

---

## Phishing Detection

![Phishing](screenshots/phishing.png)

---

## Accuracy Output

![Accuracy](screenshots/accuracy.png)


# 📈 Future Improvements

- PDF/DOCX email scanning
- QR phishing detection
- Multiple ML model comparison
- Email header analysis
- Deep learning integration

---

# 👨‍💻 Developed By

Diya

Internship Project – Cybersecurity & Machine Learning



# 📈 Future Improvements

- PDF/DOCX email scanning
- QR phishing detection
- Multiple ML model comparison
- Email header analysis
- Deep learning integration

---

# 👨‍💻 Developed By

Diya

Internship Project – Cybersecurity & Machine Learning