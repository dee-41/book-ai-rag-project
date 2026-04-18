from sentence_transformers import SentenceTransformer
import chromadb

model = SentenceTransformer('all-MiniLM-L6-v2')
client = chromadb.Client()
collection = client.create_collection("books")

def add_book_embedding(book):
    emb = model.encode(book.description).tolist()
    collection.add(documents=[book.description], ids=[str(book.id)], embeddings=[emb])

def query_rag(question):
    q_emb = model.encode(question).tolist()
    results = collection.query(query_embeddings=[q_emb], n_results=2)
    context = " ".join(results['documents'][0]) if results['documents'] else ""
    return f"Context: {context} | Answer: {question}"
