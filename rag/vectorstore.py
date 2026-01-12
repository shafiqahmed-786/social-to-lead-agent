from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings

class FakeEmbeddings(Embeddings):
    def embed_documents(self, texts):
        return [[0.0] * 384 for _ in texts]

    def embed_query(self, text):
        return [0.0] * 384

def create_vectorstore(documents):
    embeddings = FakeEmbeddings()
    vectorstore = FAISS.from_documents(
        documents=documents,
        embedding=embeddings
    )
    return vectorstore
