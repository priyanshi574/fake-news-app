Fake News Detection System 📰

📌 Project Overview

The Fake News Detection System is a Machine Learning-based web application developed using Python and Flask. It helps users identify whether a given news article is REAL or FAKE.

Users can enter news text into the web application, and the trained machine learning model predicts the result.

🚀 Features

Detects REAL and FAKE news.

Simple and user-friendly web interface.

Machine Learning-based prediction.

Displays a prediction probability score.

Handles empty text input.

Built using Flask framework.

🛠️ Technologies Used

Python

Flask

Machine Learning

Scikit-learn

HTML

CSS

Pickle

📂 Project Structure

Fake-News-Detection/
│
├── app.py
├── templates/
│   └── index.html
│
├── model/
│   ├── model.pkl
│   └── vectorizer.pkl
│
└── README.md

⚙️ Installation & Setup

Step 1: Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Open the project folder

cd Fake-News-Detection

Step 3: Install required libraries

pip install flask scikit-learn

Step 4: Run the application

python app.py

Step 5: Open in browser

http://127.0.0.1:5001

💡 How It Works

User enters news text.

The text is converted into numerical features using the saved vectorizer.

The trained machine learning model analyzes the input.

The application displays the prediction as REAL or FAKE.

🎯 Project Objective

The main objective of this project is to demonstrate how Machine Learning and Flask can be used to develop a web-based Fake News Detection application.

👩‍💻 Author

Priyanshi Maurya

GitHub: https://github.com/priyanshi574
