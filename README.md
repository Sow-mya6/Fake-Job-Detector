# 🛡 JobShield – AI Fake Job Posting Detector

JobShield is a Machine Learning-powered web application that helps job seekers identify potentially fraudulent job postings. It analyzes the text of a job description and predicts whether the posting is likely **Real** or **Fake** using Natural Language Processing (NLP) techniques.

## 🚀 Features

- Detects fake and genuine job postings
- AI-powered text classification
- Clean and responsive user interface
- Confidence score for predictions
- Highlights common scam indicators
- Built with Flask and Scikit-learn

## 🧠 Machine Learning

The model uses:

- TF-IDF Vectorization
- Logistic Regression Classifier
- Natural Language Processing (NLP)

Dataset:
- Real/Fake Job Posting Dataset (Kaggle)

## 🛠 Tech Stack

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- HTML
- CSS
- JavaScript

## 📂 Project Structure

```
fake-job-detector/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── data/
│   └── fake_job_postings.csv
│
├── model/
│   ├── model.pkl
│   ├── vectorizer.pkl
│   └── metrics.json
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## ⚙ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Fake-Job-Detector.git
```

Go into the project folder:

```bash
cd Fake-Job-Detector
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Train the model:

```bash
python train_model.py
```

Run the application:

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

## 📸 Screenshots

Add screenshots of:

- Home Page
- Prediction Result
- Scam Detection Example

## 📈 Future Improvements

- Deep Learning (BERT)
- Company Verification API
- Resume Analyzer
- Job Recommendation System
- Cloud Deployment
- User Authentication

## 👩‍💻 Author

**Sowmya Rajini**

B.Tech Artificial Intelligence & Machine Learning

Rajalakshmi Engineering College

GitHub: https://github.com/sow-mya6

---

⭐ If you found this project useful, consider giving it a star.