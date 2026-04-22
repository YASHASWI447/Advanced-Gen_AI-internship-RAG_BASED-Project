from langchain_community.embeddings import FakeEmbeddings
from langchain_community.vectorstores import Chroma

def create_db(chunks):
    embedding = FakeEmbeddings(size=384)
    db = Chroma.from_documents(chunks, embedding)
    return db