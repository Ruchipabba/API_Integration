# Import libraries
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# -----------------------------
# Step 1: Dataset
# -----------------------------
data = {
    "message": [
        "Win money now!!!",
        "Claim your free prize",
        "Congratulations you won lottery",
        "Get cash reward instantly",
        "Free entry in contest",
        "Limited time offer hurry up",
        "Hi how are you",
        "Let's meet tomorrow",
        "Are you coming to class",
        "Call me when free",
        "Lunch at 2 pm?",
        "See you soon"
    ],
    "label": [
        "spam","spam","spam","spam","spam","spam",
        "ham","ham","ham","ham","ham","ham"
    ]
}

df = pd.DataFrame(data)
df['label_num'] = df['label'].map({'ham': 0, 'spam': 1})

# -----------------------------
# Step 2: Vectorization
# -----------------------------
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['message'])
y = df['label_num']

# -----------------------------
# Step 3: Train Model
# -----------------------------
model = LogisticRegression()
model.fit(X, y)

# -----------------------------
# Step 4: Prediction Function
# -----------------------------
def predict_spam(message):
    msg_vec = vectorizer.transform([message])
    prediction = model.predict(msg_vec)[0]
    return "Spam 🚨" if prediction == 1 else "Not Spam ✅"

# -----------------------------
# Step 5: User Input Loop
# -----------------------------
print("\n📩 Spam Detection System Ready!")
print("Type 'exit' to stop.\n")

while True:
    user_input = input("Enter a message: ")

    if user_input.lower() == "exit":
        print("Exiting... 👋")
        break

    result = predict_spam(user_input)
    print("Prediction:", result)
    print("-" * 40)