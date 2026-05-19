import re
import nltk
from nltk.corpus import stopwords
import PyPDF2
import docx

# Download stopwords if not present
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

def clean_resume(resume_text):
    """
    Cleans the input text by removing URLs, hashtags, mentions, special characters, and extra whitespaces.
    """
    resume_text = re.sub('http\S+\s*', ' ', resume_text)  # remove URLs
    resume_text = re.sub('RT|cc', ' ', resume_text)  # remove RT and cc
    resume_text = re.sub('#\S+', '', resume_text)  # remove hashtags
    resume_text = re.sub('@\S+', '  ', resume_text)  # remove mentions
    resume_text = re.sub('[%s]' % re.escape("""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""), ' ', resume_text)  # remove punctuations
    resume_text = re.sub(r'[^\x00-\x7f]', r' ', resume_text) 
    resume_text = re.sub('\s+', ' ', resume_text)  # remove extra whitespace
    return resume_text.strip().lower()

def extract_text_from_pdf(file):
    """
    Extracts text from a PDF file object.
    """
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

def extract_text_from_docx(file):
    """
    Extracts text from a DOCX file object.
    """
    doc = docx.Document(file)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text

def get_suggested_skills(role):
    """
    Returns a list of recommended skills based on the predicted role.
    """
    skills_map = {
        'Data Scientist': ['Machine Learning', 'Deep Learning', 'Statistics', 'Python', 'SQL', 'TensorFlow', 'PyTorch'],
        'Web Developer': ['HTML', 'CSS', 'JavaScript', 'React', 'Node.js', 'MongoDB', 'Backend/Frontend'],
        'Java Developer': ['Java', 'Spring Boot', 'Hibernate', 'Microservices', 'Maven', 'SQL'],
        'HR': ['Recruitment', 'Employee Engagement', 'Payroll', 'Performance Management', 'Communication'],
        'DevOps Engineer': ['Docker', 'Kubernetes', 'CI/CD', 'AWS/Azure', 'Terraform', 'Linux'],
        'Android Developer': ['Kotlin', 'Java', 'Android SDK', 'Firebase', 'Retrofit', 'MVVM'],
    }
    return skills_map.get(role, ["Communication", "Project Management", "Technical Skills"])
