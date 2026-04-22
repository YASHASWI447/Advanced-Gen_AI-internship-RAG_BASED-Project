from src.loader import load_pdf
from src.llm import generate_answer

# Load full document once
docs = load_pdf("data/customer_support_faq.pdf")

# combine all text
full_text = "\n".join([d.page_content for d in docs])

while True:
    query = input("\nAsk: ")

    if query.lower() == "exit":
        break

    answer = generate_answer(query, full_text)

    print("\nAnswer:", answer)