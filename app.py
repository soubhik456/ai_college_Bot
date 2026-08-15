from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv
import json
import os

print("APP STARTED")

# Load .env file
load_dotenv()

app = Flask(__name__)

# Get API key
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("ERROR: OPENAI_API_KEY not found in .env file")
else:
    print("API KEY FOUND")

# Create OpenAI client
client = OpenAI(api_key=api_key)


# Load college information
try:
    with open("college_data.json", "r", encoding="utf-8") as file:
        college_data = json.load(file)

    print("COLLEGE DATA LOADED")

except Exception as e:
    print("COLLEGE DATA ERROR:", e)
    college_data = {}


def get_college_context():
    return json.dumps(college_data, indent=2)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    try:

        data = request.get_json()

        if not data:
            return jsonify({
                "reply": "No data received."
            }), 400

        user_message = data.get("message", "").strip()

        print("USER MESSAGE:", user_message)

        if not user_message:
            return jsonify({
                "reply": "Please enter a question."
            })

        college_context = get_college_context()

        system_prompt = f"""
You are an AI College Assistant.

Answer questions about the college using the college information
provided below.

COLLEGE INFORMATION:

{college_context}

Rules:

1. Answer in a friendly and simple way.
2. Use the college information whenever possible.
3. Do not invent college information.
4. If the information is not available, say:
   "Sorry, I don't have that information."
5. You can answer greetings such as hello or hi.
6. Keep answers concise and suitable for college students.
"""

        print("SENDING REQUEST TO OPENAI...")

        response = client.chat.completions.create(

            model="gpt-4o-mini",

            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],

            temperature=0.3
        )

        answer = response.choices[0].message.content

        print("AI RESPONSE:", answer)

        return jsonify({
            "reply": answer
        })

    except Exception as e:

        print("================================")
        print("CHAT ERROR:")
        print(type(e).__name__)
        print(str(e))
        print("================================")

        return jsonify({
            "reply": "Sorry, something went wrong. Please check the server terminal."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)