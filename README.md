# AI Resume Prediction System

## 📌 Project Overview

The **AI Resume Prediction System** is a machine learning based web application that predicts the category or domain of a resume by analyzing its content.

Users can upload their resumes, and the system processes the text using machine learning techniques to predict the most suitable job category.

This project is developed using:

* Python
* Flask
* Machine Learning
* HTML/CSS
* Pickle Model Files

---

# 🚀 Features

* Upload Resume PDF/Text
* Resume Text Processing
* Machine Learning Prediction
* User Friendly Interface
* Fast and Accurate Results
* Web Based Application

---

# 🛠️ Technologies Used

| Technology    | Purpose                |
| ------------- | ---------------------- |
| Python        | Backend Development    |
| Flask         | Web Framework          |
| HTML/CSS      | Frontend Design        |
| Scikit-learn  | Machine Learning Model |
| Pickle (.pkl) | Model Storage          |

---

# 📂 Project Structure

```bash
ai resume/
│
├── app.py                # Main Flask application
├── main.py               # Additional execution file
├── index.html            # Frontend page
├── clf.pkl               # Trained ML model
├── encoder.pkl           # Label encoder
├── utils.py              # Utility functions
├── stitch_design/        # UI design files
└── __pycache__/          # Python cache files
```

---

# ⚙️ Installation Steps

## 1️⃣ Clone the Repository

```bash
git clone <your-github-repository-link>
```

## 2️⃣ Open Project Folder

```bash
cd ai-resume-prediction
```

## 3️⃣ Install Required Libraries

```bash
pip install flask scikit-learn pandas numpy
```

## 4️⃣ Run the Application

```bash
python app.py
```

---

# ▶️ How It Works

1. User uploads a resume.
2. Resume text is extracted.
3. Text preprocessing is performed.
4. Machine learning model analyzes the data.
5. Predicted job category is displayed.

---

# 📊 Machine Learning Workflow

```text
Resume Upload
      ↓
Data Processing
      ↓
Feature Extraction
      ↓
ML Prediction
      ↓
Final Result
```

---

# 💡 Future Improvements

* Add PDF resume parsing
* Improve prediction accuracy
* Add multiple job role predictions
* Deploy on cloud platform
* Better UI/UX design

---

# 📷 Screenshots

Add your project screenshots here.

Example:

* Home Page
* Resume Upload Page
* Prediction Result Page

---

# 👨‍💻 Author

**Vaibhav Sahu**

---

# 📄 License

This project is created for educational and learning purposes.

---

# ⭐ Conclusion

The AI Resume Prediction System helps automate resume classification using machine learning techniques. It reduces manual effort and provides quick prediction results through a simple web interface.
