from flask import Flask, render_template, request
import pickle
import os

app = Flask(__name__)

# Load model safely
model_path = "model/model.pkl"
vectorizer_path = "model/vectorizer.pkl"

if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
    print("Model files not found! Run train_model.py first.")
    exit()

model = pickle.load(open(model_path, "rb"))
vectorizer = pickle.load(open(vectorizer_path, "rb"))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        news = request.form['news']

        if not news.strip():
            return render_template('index.html', result="Please enter news text")

        vec = vectorizer.transform([news])

        prediction = model.predict(vec)[0]
        prob = model.predict_proba(vec)[0][1]

        result = "REAL" if prediction == 1 else "FAKE"
        confidence = round(prob * 100, 2)

        return render_template('index.html',
                               result=result,
                               confidence=confidence)

    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    print("Starting Flask App...")
    app.run(debug=True, port=5001)