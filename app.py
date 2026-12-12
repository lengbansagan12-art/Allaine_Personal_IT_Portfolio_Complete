from flask import Flask, render_template, request, redirect, flash
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        flash("Please complete all fields.", "error")
        return redirect("/#contact")

    # Demo behavior: validates the form and shows a confirmation.
    # Connect an email service or database here to receive/store messages.
    flash(f"Thank you, {name}! Your message was submitted in this demo.", "success")
    return redirect("/#contact")

if __name__ == "__main__":
    app.run(debug=True)
