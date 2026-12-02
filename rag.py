import chromadb
from chromadb.utils import embedding_functions
ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
db = chromadb.PersistentClient(path="./chroma_db")
col = db.get_or_create_collection("docs", embedding_function=ef)
def add_docs(texts, source="doc"):
    chunks = []
    for t in texts:
        chunks += [t[i:i+800] for i in range(0, len(t), 700)]
    start = col.count()
    col.add(documents=chunks, ids=[f"{source}-{start+i}" for i in range(len(chunks))])
def retrieve(query, k=4):
    if col.count() == 0:
        return []
    return col.query(query_texts=[query], n_results=min(k, col.count()))["documents"][0]
