import os, chromadb
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine(os.getenv("DB_URL"), pool_pre_ping=True)
Session = sessionmaker(bind=engine, autoflush=False, autocommit=False)
chroma = chromadb.HttpClient(host=os.getenv("CHROMA_HOST","localhost"), port=int(os.getenv("CHROMA_PORT","8000")))
kb = chroma.get_or_create_collection("knowledge_base")