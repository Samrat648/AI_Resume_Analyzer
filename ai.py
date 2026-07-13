import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL = "qwen2.5:3b"


def analyze_resume(text):

    prompt = f"""
You are an AI Resume Analyzer.

Analyze this resume.

Provide:

1. Resume Summary

2. Skills

3. Strengths

4. Weaknesses

5. Improvement Suggestions

6. Recommended Job Roles

Resume:

{text}
"""

    response = requests.post(

        OLLAMA_URL,

        json={
            "model":MODEL,
            "prompt":prompt,
            "stream":False
        }

    )

    if response.status_code==200:
        return response.json()["response"]

    return "Unable to connect to Ollama."