import pandas as pd
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

# Load dataset
df = pd.read_csv("dataset/emails.csv", encoding='latin-1')

# Keep required columns
df = df[['v1', 'v2']]

# Rename columns
df.columns = ['label', 'email_text']

# Convert labels
df['label'] = df['label'].map({
    'ham': 0,
    'spam': 1
})

# Text cleaning function
def clean_text(text):

    text = str(text).lower()

    # remove URLs
    text = re.sub(r"http\\S+", "", text)

    # remove special characters
    text = re.sub(r"[^a-zA-Z]", " ", text)

    return text

# Apply cleaning
df['cleaned_text'] = df['email_text'].apply(clean_text)

# Convert text into numerical features
vectorizer = TfidfVectorizer(stop_words='english')

X = vectorizer.fit_transform(df['cleaned_text'])

# Labels
y = df['label']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = LogisticRegression()

model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy:")
print(accuracy)

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)
import pickle

# Save model
pickle.dump(model, open("model/phishing_model.pkl", "wb"))

# Save vectorizer
pickle.dump(vectorizer, open("model/vectorizer.pkl", "wb"))

print("\nModel Saved Successfully")