
from fastapi import FastAPI
import json
from openai import OpenAI

app = FastAPI()
client = OpenAI()

@app.get("/presentation")
def presentation():
    with open("outline.json") as f:
        outline = json.load(f)

    slides = []
    for s in outline:
        prompt = f"Explain {s['title']} for corporate IT audience"
        r = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role":"user","content":prompt}]
        )
        slides.append({
            "title": s["title"],
            "script": r.choices[0].message.content,
            "duration": s["duration"]
        })
    return slides
