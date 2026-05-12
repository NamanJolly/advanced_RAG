import chromadb
from chromadb.config import Settings
from langchain.vectorstores import Chroma
from langchain.embeddings.openai import OpenAIEmbeddings

class VectorStore:
    def __init__(self,path):
        self.embeddings = OpenAIEmbeddings()
        self.vector_store = Chroma(
            client_settings=Settings(anonymized_telemetry=False),
            persist_directory=path
            )
        # LangChain 0.0.x passes embed_documents as a bare function into Chroma.
        # Newer chromadb versions expect a richer embedding function object there.
        # Set embeddings after collection creation so add/search still use OpenAI vectors.
        self.vector_store._embedding_function = self.embeddings
        
    def add_documents(self, documents):
        self.vector_store.add_documents(documents)
        
    def similarity_search(self, query, k=4):
        return self.vector_store.similarity_search(query, k=k)