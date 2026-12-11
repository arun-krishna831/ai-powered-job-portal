
import os
from pathlib import Path

import pymupdf
from dotenv import load_dotenv
from groq import Groq


# Project root folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load API key from .env
load_dotenv(BASE_DIR / ".env")


def extract_text_from_pdf(pdf_file):

    pdf_file.seek(0)

    document = pymupdf.open(
        stream=pdf_file.read(),
        filetype="pdf"
    )

    extracted_text = ""

    for page in document:
        extracted_text += page.get_text()

    document.close()

    if not extracted_text.strip():
        raise ValueError("No readable text found in the PDF.")

    return extracted_text



def analyze_resume(resume_text):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("Groq API key is missing.")

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": """
                You are an AI resume analyzer.

                Analyze the provided resume and return your
                response in valid JSON format only.

                Use exactly these fields:

                {
                    "skills": [],
                    "experience_summary": "",
                    "strengths": [],
                    "improvements": [],
                    "recommended_skills": []
                }

                Rules:
                - Identify technical and professional skills.
                - Summarize the candidate's experience.
                - Identify strengths based on the resume.
                - Suggest improvements.
                - Recommend relevant skills to develop.
                - Do not invent information.
                - Do not make hiring decisions.
                """
            },
            {
                "role": "user",
                "content": f"Analyze this resume:\n\n{resume_text}"
            }
        ],
        temperature=0.3,
        max_tokens=2500,
        response_format={"type": "json_object"}
    )

    analysis = response.choices[0].message.content

    if not analysis:
        raise ValueError("Groq returned an empty analysis.")

    import json

    return json.loads(analysis)
