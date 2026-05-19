import streamlit as st
import joblib
import os
from utils import clean_resume, extract_text_from_pdf, extract_text_from_docx, get_suggested_skills

# Page configuration
st.set_page_config(page_title="AI Resume Predictor", page_icon="📄", layout="wide")

# Load models
@st.cache_resource
def load_assets():
    if not os.path.exists('clf.pkl'):
        return None, None, None
    clf = joblib.load('clf.pkl')
    tfidf = joblib.load('tfidf.pkl')
    le = joblib.load('encoder.pkl')
    return clf, tfidf, le

clf, tfidf, le = load_assets()

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "About"])

if page == "Home":
    st.title("🚀 AI Resume Prediction System")
    st.markdown("Upload your resume to find your ideal job role and get skill recommendations.")

    if clf is None:
        st.warning("⚠️ Model not found! Please run `python model_training.py` first to generate the classifier.")
    else:
        uploaded_file = st.file_uploader("Upload Resume (PDF, DOCX, or TXT)", type=["pdf", "docx", "txt"])

        if uploaded_file is not None:
            with st.spinner("Processing..."):
                # Extract text
                if uploaded_file.type == "application/pdf":
                    resume_text = extract_text_from_pdf(uploaded_file)
                elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
                    resume_text = extract_text_from_docx(uploaded_file)
                else:
                    resume_text = str(uploaded_file.read(), 'utf-8')

                # Clean text
                cleaned_text = clean_resume(resume_text)
                
                # Vectorize
                input_features = tfidf.transform([cleaned_text])
                
                # Predict
                prediction_id = clf.predict(input_features)[0]
                category_name = le.inverse_transform([prediction_id])[0]
                
                # Probability (Confidence)
                try:
                    probs = clf.predict_proba(input_features)
                    confidence = probs.max() * 100
                except:
                    confidence = 100.0 # Fallback if probabilities aren't enabled

                # Display Results
                st.divider()
                col1, col2 = st.columns(2)
                
                with col1:
                    st.success(f"### Predicted Role: **{category_name}**")
                    st.info(f"Confidence Score: {confidence:.2f}%")
                
                with col2:
                    st.write("### Suggested Skills to Add:")
                    suggestions = get_suggested_skills(category_name)
                    for skill in suggestions:
                        st.markdown(f"- {skill}")

                st.divider()
                with st.expander("Show Extracted Text"):
                    st.write(resume_text)

elif page == "About":
    st.title("About the Project")
    st.write("""
    This system uses Natural Language Processing (NLP) and Machine Learning (K-Nearest Neighbors) to classify resumes.
    
    **Features:**
    - PDF/Text Extraction
    - Text Cleaning & Vectorization (TF-IDF)
    - Role Prediction
    - Skill Gap Recommendations
    
    **Built with:** Python, Scikit-Learn, Streamlit, and PyPDF2.
    """)

# Custom CSS for premium look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #ff4b4b;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)
