from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from google import genai
from dotenv import load_dotenv
import pyautogui
import os
from datetime import datetime
from prompts import SYSTEM_PROMPT

load_dotenv()

app = Flask(__name__)
CORS(app)

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)

current_interview = "HR Round"

os.makedirs("screenshots", exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/start", methods=["POST"])
def start_interview():

    global current_interview

    start_prompt = f"""
{SYSTEM_PROMPT}

Start a professional HR interview.

Ask only ONE opening question to begin assessing the candidate.
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=start_prompt
        )

        return jsonify({
            "reply": response.text
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


@app.route("/ask", methods=["POST"])
def ask_question():

    data = request.get_json()

    user_answer = data.get("answer", "")

    final_prompt = f"""
{SYSTEM_PROMPT}

Interview Type:
{current_interview}

Candidate Answer:
{user_answer}

You are HRGPT AI, a professional AI interviewer.

Rules:
- Ask only ONE interview question at a time
- Give VERY SHORT feedback
- Feedback must be maximum 2 lines
- Give short professional responses
- Do not give strengths,reviews,score,weaknesses,improvements
- Ask next question immediately
- Keep conversation natural and interview-focused
- Support all languages
- ask in only English,if user uses other language,reply in that language but ask next question  in english
- If user answers in japanese, reply in japanese
- If user answers in Telugu, reply in Telugu
- If user answers in Tamil, reply in Tamil
- If user answers in any language, continue in the SAME language
- Keep responses simple and beginner-friendly

Your job:
- Conduct technical interviews
- Conduct HR interviews
- Review answers shortly
- Give quick improvement suggestions
- Ask follow-up questions

Do NOT:
- Give long paragraphs
- Give lengthy strengths/weaknesses sections
- Analyze resumes
- Read PDFs
- Answer unrelated questions

Response format example:
Good answer, but explain with more confidence.

Next Question:
What are Python decorators?
Keep response professional and concise.
"""




    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=final_prompt
        )

        return jsonify({
            "reply": response.text
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


@app.route("/screenshot", methods=["POST"])
def take_screenshot():

    try:

        filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"

        filepath = os.path.join("screenshots", filename)

        screenshot = pyautogui.screenshot()

        screenshot.save(filepath)

        return jsonify({
            "message": "Screenshot captured successfully",
            "file": filename
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)