import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.multiclass import OneVsRestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn import metrics
import joblib
import os
from utils import clean_resume

def train_model(data_path='UpdatedResumeDataSet.csv'):
    # Check if dataset exists, otherwise create a tiny dummy one for demonstration
    if not os.path.exists(data_path):
        print(f"Warning: {data_path} not found. Creating dummy data for demonstration.")
        dummy_data = {
            'Category': [
                'Data Scientist', 'Web Developer', 'Java Developer', 'HR', 
                'Data Scientist', 'Web Developer', 'Java Developer', 'HR',
                'Data Scientist', 'Web Developer', 'Java Developer', 'HR'
            ],
            'Resume': [
                'I am a data scientist with skills in machine learning and python.',
                'Full stack web developer experienced in React and Node.js.',
                'Experienced Java developer with Spring Boot knowledge.',
                'Human resources professional specializing in recruitment.',
                'Data scientist specializing in deep learning and stats.',
                'Frontend developer with expertise in HTML CSS and JS.',
                'Java engineer working on enterprise applications.',
                'HR manager with experience in talent acquisition.',
                'Machine learning engineer focused on NLP.',
                'Web designer with a passion for UI/UX.',
                'Backend developer using Spring Boot and microservices.',
                'Recruiter with experience in tech hiring.'
            ]
        }
        df = pd.DataFrame(dummy_data)
    else:
        df = pd.read_csv(data_path)

    print("Cleaning resumes...")
    df['cleaned_resume'] = df['Resume'].apply(lambda x: clean_resume(x))

    # Encoding categories
    le = LabelEncoder()
    df['Category'] = le.fit_transform(df['Category'])

    # Vectorization
    tfidf = TfidfVectorizer(stop_words='english')
    X = tfidf.fit_transform(df['cleaned_resume'])
    y = df['Category']

    # Splitting data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Model training
    print("Training model...")
    clf = OneVsRestClassifier(KNeighborsClassifier())
    clf.fit(X_train, y_train)

    # Evaluation
    prediction = clf.predict(X_test)
    accuracy = metrics.accuracy_score(y_test, prediction)
    print(f"Model Training Complete. Accuracy: {accuracy:.2f}")

    # Saving assets
    joblib.dump(clf, 'clf.pkl')
    joblib.dump(tfidf, 'tfidf.pkl')
    joblib.dump(le, 'encoder.pkl')
    print("Model assets saved: clf.pkl, tfidf.pkl, encoder.pkl")

if __name__ == "__main__":
    train_model()
