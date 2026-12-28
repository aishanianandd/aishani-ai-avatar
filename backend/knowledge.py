
import json
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "aishani.json")


def load_knowledge():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


knowledge = load_knowledge()

STOP_WORDS = {
    "what", "where", "when", "who", "why", "how",
    "does", "did", "has", "have", "had",
    "with", "about", "tell", "give", "show",
    "aishani", "aishanis", "her", "she", "the",
    "and", "for", "from", "that", "this", "was",
    "were", "are", "is", "me", "go", "to", "at"
}

KEYWORD_MAP = {
    "college": "education",
    "school": "education",
    "university": "education",
    "study": "education",
    "studying": "education",
    "major": "education",
    "degree": "education",
    "graduation": "education",
    "graduate": "education",
    "job": "experience",
    "jobs": "experience",
    "intern": "experience",
    "internship": "experience",
    "internships": "experience",
    "work": "experience",
    "worked": "experience",
    "project": "projects",
    "built": "projects",
    "coding": "skills",
    "languages": "skills",
    "clubs": "leadership_and_involvement",
    "leadership": "leadership_and_involvement",
    "organizations": "leadership_and_involvement",
    "hobbies": "interests",
    "dance": "leadership_and_involvement"
}


def get_search_words(question):
    question = question.lower()
    question = re.sub(r"[^a-z0-9+#\s]", "", question)

    return [
        word for word in question.split()
        if len(word) > 1 and word not in STOP_WORDS
    ]


def search_knowledge(question, limit=5):
    words = get_search_words(question)
    results = []

    for section, data in knowledge.items():

        if section == "answering_rules":
            continue

        items = data if isinstance(data, list) else [data]

        for item in items:
            text = json.dumps(item, ensure_ascii=False)
            searchable = (section + " " + text).lower()
            score = 0

            for word in words:
                if word in searchable:
                    score += 2

                if KEYWORD_MAP.get(word) == section:
                    score += 5

                if word == section:
                    score += 5

            if score > 0:
                results.append({
                    "text": text,
                    "path": section,
                    "score": score
                })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:limit]


if __name__ == "__main__":
    question = "What college does Aishani go to?"

    for result in search_knowledge(question):
        print(result["score"], "-", result["text"])
