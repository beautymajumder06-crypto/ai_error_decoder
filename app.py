from flask import Flask, render_template, request
from openai import OpenAI
import os

app = Flask(__name__)

# OpenAI Client Setup
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# -------------------------------
# Routes
# -------------------------------

# Home page
@app.route("/")
def index():
    return render_template("index.html")

# About Us page
@app.route("/aboutus")
def aboutus():
    return render_template("aboutus.html")

# Contact Us page
@app.route("/contactus")
def contactus():
    return render_template("contactus.html")

# Error Decoder page
@app.route("/error_decoder", methods=["GET"])
def show_error_decoder():
    return render_template("error_decoder.html")

# POST route for AJAX decode requests
@app.route("/decode_error", methods=["POST"])
def error_decoder():
    if not request.is_json:
        return "Error: Request must be JSON", 400

    data = request.get_json()
    error_text = data.get("error", "").strip()
    language = data.get("language", "auto")

    if not error_text:
        return "Error: No error provided", 400

    try:
        prompt = f"""
Explain the following error in simple, beginner-friendly terms.
Include:
Error type
Meaning
Cause
How to fix
Short code example if applicable

Language: {language}
Error message:
{error_text}
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert programming assistant. "
                        "Respond in plain text only. "
                        "Do not use bold text, markdown, headings, bullet points, or special formatting."
                    )
                },
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=500
        )

        content = response.choices[0].message.content.strip()

        return content

    except Exception as e:
        return f"Failed to decode error: {str(e)}", 500

# -------------------------------
# Run app
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True, port=9020)
