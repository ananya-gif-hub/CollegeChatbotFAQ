"""Answer sample college FAQs using local JSON data."""
import json
import re
from pathlib import Path

with Path(__file__).with_name("faqs.json").open(encoding="utf-8") as file:
    FAQS = json.load(file)["faqs"]

def normalize(question):
    return " ".join(re.findall(r"[a-z0-9]+", question.casefold()))

def get_questions():
    return [faq["question"] for faq in FAQS]

def get_answer(user_question):
    query = normalize(user_question)
    if not query:
        return "Please enter a question."
    for faq in FAQS:
        phrases = [faq["question"], *faq.get("aliases", [])]
        if any(normalize(phrase) == query for phrase in phrases):
            return faq["answers"]
    return "Sorry, I don't have an answer for that question. Try one of the sample questions."
