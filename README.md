# Personal IT Portfolio

A responsive pink-themed personal portfolio built with HTML, CSS, JavaScript, and Python Flask.

## Features
- Responsive navigation for desktop and mobile
- Hero, About, Projects, Skills, Experience, and Contact sections
- Contact form validation and demo confirmation
- No personal photos required

## Run locally
1. Install Python 3.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended):
   - Windows: `py -m venv venv`
   - Windows PowerShell: `venv\\Scripts\\Activate.ps1`
4. Install dependencies: `pip install -r requirements.txt`
5. Start the app: `python app.py`
6. Open `http://127.0.0.1:5000` in your browser.

## Before submitting
- Replace the sample GitHub and LinkedIn links in `templates/index.html`.
- Replace `your.email@example.com` with your real email.
- Add your actual resume PDF and link it.
- Check every project description and keep only work you can explain.
- Update the skills list to include only technologies you have practiced.
- Push the project to a public GitHub repository and add its URL to your portfolio.

## Deployment note
This Flask version needs a Python-capable host (for example, Render or PythonAnywhere). GitHub Pages does not run Flask/Python server code. The contact form currently demonstrates validation and a confirmation only; connect an email provider or database if you need to receive and store submissions.
