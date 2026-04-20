import ollama
from config import OLLAMA_MODEL

def extract_entities(text):
    prompt = f"""
    Extract structured knowledge from the given text.

    Identify ALL important entities and relationships.

    Entities may include (but not limited to):
    - People
    - Organizations
    - Locations
    - Technologies
    - Diseases
    - Concepts
    - Events

    Relationships should capture meaningful connections such as:
    - works at
    - collaborates with
    - leads
    - develops
    - uses
    - located in
    - treats
    - causes
    - related to
    - part of

    Extract as MANY valid entities and relationships as possible.

    Rules:
    - Do not miss important entities
    - Keep entity names clean and meaningful
    - Ensure relationships connect valid entities
    - Avoid duplicates

    Prefer extracting more entities even if some are loosely connected.

    Return STRICT JSON only:

    {{
        "entities": [
            {{"name": "...", "type": "..."}}
        ],
        "relationships": [
            {{"source": "...", "target": "...", "relation": "..."}}
        ]
    }}

    Text:
    {text}
    """

    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]
def generate_answer(prompt):
    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]