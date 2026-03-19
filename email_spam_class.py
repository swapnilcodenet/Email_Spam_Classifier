import tkinter as tk
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

emails = [
    "Your PAN CARD will be blocked",
    "Flipkart Sale Live now",
    "Amazon wishlist item on sale",
    "Get credit card loan",
    "Vishal Mega Mart sale",
    "Click on this link to verify you bank account"
]

labels = [1, 1, 0, 0, 1, 0]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(emails)

model = LogisticRegression()
model.fit(X, labels)

def predict():
    text = entry.get()

    if text.strip() == "":
        result.config(text="Enter email text")
        return

    transformed = vectorizer.transform([text])
    prediction = model.predict(transformed)[0]

    if prediction == 1:
        result.config(text="Spam")
    else:
        result.config(text="Not Spam")

root = tk.Tk()
root.title("Email Spam Classifier")
root.geometry("400x200")

tk.Label(root, text="Enter Email Text", font=("Consolas", 12)).pack(pady=10)

entry = tk.Entry(root, font=("Consolas", 12), width=40)
entry.pack(pady=5)

tk.Button(root, text="Classify", font=("Consolas", 12), command=predict).pack(pady=10)

result = tk.Label(root, text="", font=("Consolas", 14))
result.pack(pady=10)

root.mainloop()