from flask import Flask, request, jsonify, render_template, session
from dotenv import load_dotenv
import anthropic
import os
import PyPDF2
import io

load_dotenv()

app = Flask(__name__)
app.secret_key = os.urandom(24)
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def extract_text_from_file(file):
    if file.filename.endswith('.pdf'):
        reader = PyPDF2.PdfReader(io.BytesIO(file.read()))
        return " ".join(page.extract_text() for page in reader.pages)
    else:
        return file.read().decode('utf-8')

def analyze_application(resume_text, job_description, language, mode):
    prompt = f"""
    You are LaunchPad AI, an expert career coach and professional resume writer 
    helping job seekers land their dream jobs. You specialize in helping 
    international students, young professionals, and foreign workers navigate 
    the job market.

    Mode: {mode}
    Language to respond in: {language}

    {"Job Description: " + job_description if job_description else "No specific job description provided - give general improvements."}

    Resume/Profile:
    {resume_text}

    Provide a comprehensive analysis with exactly these sections:

    1. MATCH SCORE 🎯
    Give a percentage match score between the resume and job description.
    Explain briefly why.

    2. TAILORED RESUME ✨
    Rewrite the resume to match the job description perfectly.
    Use strong action verbs and quantify achievements where possible.
    Format it professionally and completely.

    3. COVER LETTER ✉️
    Write a compelling, personalized cover letter for this specific role.
    Make it warm, professional, and authentic.

    4. MISSING INFORMATION 🔍
    List any important information that is missing from the resume that 
    would strengthen the application. Ask the user to provide these.

    5. IMPROVEMENT TIPS 💡
    List specific tips to improve this application and increase chances 
    of getting an interview.

    Be thorough, encouraging, and specific. The user may be new to the 
    job market or unfamiliar with local hiring practices.
    Respond entirely in {language}.
    """

    message = client.messages.create(
        model="claude-opus-4-20250514",
        max_tokens=4000,
        messages=[{"role": "user", "content": prompt}]
    )

    return message.content[0].text

def build_resume_from_scratch(answers, language):
    prompt = f"""
    You are LaunchPad AI, an expert resume writer and career coach.
    
    A user has answered a series of questions to build their resume from scratch.
    Using their answers, create a complete professional resume and cover letter.
    
    User's information:
    {answers}
    
    Language to respond in: {language}
    
    Provide exactly these sections:

    1. COMPLETE RESUME ✨
    Create a polished, professional resume from the information provided.
    Format it properly with all standard sections.
    Use strong action verbs and professional language.

    2. COVER LETTER ✉️
    Write a compelling cover letter based on their profile.
    If they provided a target job or industry, tailor it accordingly.

    3. MISSING INFORMATION 🔍
    List any important details that would make this resume stronger.
    Ask the user to provide these for an even better result.

    4. IMPROVEMENT TIPS 💡
    Give specific advice on skills to develop, certifications to get,
    or experiences to pursue to strengthen their profile.

    Be encouraging, thorough, and professional.
    Respond entirely in {language}.
    """

    message = client.messages.create(
        model="claude-opus-4-20250514",
        max_tokens=4000,
        messages=[{"role": "user", "content": prompt}]
    )

    return message.content[0].text

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    mode = request.form.get('mode', 'upload')
    language = request.form.get('language', 'English')
    job_description = request.form.get('job_description', '')

    if mode == 'scratch':
        answers = request.form.get('scratch_answers', '')
        result = build_resume_from_scratch(answers, language)
    else:
        file = request.files.get('resume')
        if file and file.filename:
            resume_text = extract_text_from_file(file)
        else:
            resume_text = request.form.get('resume_text', '')

        if not resume_text:
            return jsonify({"error": "Please provide your resume"}), 400

        result = analyze_application(resume_text, job_description, language, mode)

    return jsonify({"result": result})

@app.route('/disclaimer')
def disclaimer():
    return render_template('disclaimer.html')

@app.route('/privacy')
def privacy():
    return render_template('privacy.html')

@app.route('/terms')
def terms():
    return render_template('terms.html')

if __name__ == '__main__':
    # debug=False for safety; set FLASK_DEBUG=1 locally if you need the debugger.
    app.run(debug=os.getenv("FLASK_DEBUG") == "1")