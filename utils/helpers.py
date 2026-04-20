import json

def safe_json_parse(text):
    try:
        start = text.find("{")
        end = text.rfind("}") + 1
        return json.loads(text[start:end])
    except:
        return {"entities": [], "relationships": []}


def build_prompt(context_chunks, question):
    context = "\n".join(context_chunks)

    return f"""
    Answer based ONLY on the context.

    Context:
    {context}

    Question:
    {question}
    """