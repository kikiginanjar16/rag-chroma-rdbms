from fastapi import FastAPI
from synthesizer import classify, synthesize
from sql_agent import generate_sql, run_sql
from retriever import retrieve

app = FastAPI()

@app.get("/ask")
def ask(q: str):
    intent = classify(q)
    sql_res = passages = None
    if intent in ("quant","hybrid"):
        sql = generate_sql(q)
        sql_res = run_sql(sql)
    if intent in ("qual","hybrid"):
        passages = retrieve(q, k=5)
    answer = synthesize(q, sql_res, passages)
    return {"intent": intent, "sql": sql_res, "passages": passages, "answer": answer}
