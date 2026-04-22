from langchain_openai import ChatOpenAI
import os

# Set your OpenAI API key in environment variable OPENAI_API_KEY
# os.environ["OPENAI_API_KEY"] = "your-api-key-here"

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0
)

def generate_answer(query, context):
    if not context.strip():
        return "I don't know"

    query_words = query.lower().split()

    # split into sentences
    sentences = context.replace("\n", " ").split(".")

    best_sentence = ""
    max_score = 0

    for s in sentences:
        s_clean = s.strip().lower()

        # skip bad lines
        if len(s_clean) < 10 or "faq" in s_clean:
            continue

        # better scoring: exact keyword match
        score = 0
        for word in query_words:
            if word in s_clean:
                score += 2   # keyword match weight

        # bonus if important words match
        if "contact" in query.lower() and ("email" in s_clean or "phone" in s_clean):
            score += 5

        if "refund" in query.lower() and "refund" in s_clean:
            score += 5

        if "return" in query.lower() and "return" in s_clean:
            score += 5

        if score > max_score:
            max_score = score
            best_sentence = s

    if best_sentence and max_score > 0:
        return best_sentence.strip() + "."

    return "I don't know"