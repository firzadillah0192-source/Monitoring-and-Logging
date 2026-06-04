import joblib

# Load model dan vectorizer
model = joblib.load("model.pkl")
tfidf = joblib.load("tfidf.pkl")

while True:
    text = input("Masukkan kalimat (ketik exit untuk keluar): ")
    if text.lower() == "exit":
        break
    vector = tfidf.transform([text])
    pred = model.predict(vector)[0]
    if pred == 1:
        print("Prediksi : Positive\n")
    else:
        print("Prediksi : Negative\n")
