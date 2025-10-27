from deps import kb
from openai import OpenAI
client = OpenAI()

def retrieve(query:str, k:int=5):
    q_emb = client.embeddings.create(model="text-embedding-3-large", input=[query]).data[0].embedding
    res = kb.query(query_embeddings=[q_emb], n_results=k, include=["documents","metadatas","distances"])
    items = []
    for i in range(len(res["documents"][0])):
        items.append({"text": res["documents"][0][i], "meta": res["metadatas"][0][i], "score": float(res["distances"][0][i])})
    return items
