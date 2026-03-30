from flask import Flask, render_template, request
import os
import pdfplumber
from db import insert_resume

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

# Auto-create uploads folder if it doesn't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# 🔹 Full skill list
skills_list = [

    # Programming Languages
    "python", "java", "c", "c++", "javascript", "typescript", "ruby", "php", "swift", "kotlin", "rust",

    # Web Development
    "html", "css", "react", "angular", "vue", "node.js", "express", "django", "flask", "bootstrap", "tailwind",

    # Databases
    "mysql", "postgresql", "mongodb", "sqlite", "oracle", "firebase", "redis",

    # Data Science & AI
    "machine learning", "deep learning", "nlp", "data analysis", "pandas", "numpy", "matplotlib", "tensorflow", "pytorch", "scikit-learn",

    # Cloud & DevOps
    "aws", "azure", "google cloud", "docker", "kubernetes", "jenkins", "ci/cd", "linux", "bash",

    # Tools & Platforms
    "git", "github", "gitlab", "jira", "figma", "postman", "vscode",

    # Mobile Development
    "android", "ios", "react native", "flutter",

    # Cybersecurity
    "network security", "penetration testing", "ethical hacking", "cryptography",

    # Soft Skills
    "communication", "teamwork", "leadership", "problem solving", "time management"
]

# Job roles and required skills
job_roles = {
    "Web Developer": ["html", "css", "javascript", "react", "node.js"],
    "Data Analyst": ["python", "sql", "excel", "pandas", "numpy"],
    "AI Engineer": ["python", "machine learning", "deep learning", "tensorflow", "pytorch"]
}

# Extract skills from PDF
def extract_skills(filepath):
    text = ""
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text()

    found = []
    for skill in skills_list:
        if skill.lower() in text.lower():
            found.append(skill)

    return found

# Match job roles based on skills
def match_job_roles(skills):
    matched_roles = []

    for role, req in job_roles.items():
        match = len(set(skills) & set(req))
        if match >= 2:  # At least 2 skills match
            matched_roles.append(role)

    return matched_roles

# Calculate resume score
def calculate_score(skills):
    total_required = ["python", "sql", "html", "css", "javascript", "machine learning", "react", "node.js"]
    matched = len(set(skills) & set(total_required))
    score = int((matched / len(total_required)) * 100)
    return score

# Suggestions based on missing skills
def get_suggestions(missing):
    suggestions = []

    if "machine learning" in missing:
        suggestions.append("Learn Machine Learning basics")

    if "sql" in missing:
        suggestions.append("Improve SQL skills")

    if "javascript" in missing:
        suggestions.append("Add JavaScript projects")

    if "react" in missing:
        suggestions.append("Learn React framework")

    if "node.js" in missing:
        suggestions.append("Learn Node.js for backend")

    if not suggestions:
        suggestions.append("Great resume! Keep improving 🚀")

    return suggestions

# Home route
@app.route("/")
def home():
    return render_template("index.html")

# Upload route
@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["resume"]

    if file:
        path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(path)

        skills = extract_skills(path)
        required_skills = ["python", "sql", "machine learning", "javascript", "react", "node.js"]
        missing = list(set(required_skills) - set(skills))

        score = calculate_score(skills)
        roles = match_job_roles(skills)
        suggestions = get_suggestions(missing)

        insert_resume(file.filename, ",".join(skills))

        return render_template("result.html",
                               skills=skills,
                               missing=missing,
                               score=score,
                               roles=roles,
                               suggestions=suggestions)

    return "Upload Failed"

if __name__ == "__main__":
    app.run(debug=True)