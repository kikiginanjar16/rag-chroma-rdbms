from openai import OpenAI
client = OpenAI()

def classify(q:str)->str:
    ql = q.lower()
    if any(k in ql for k in ["berapa","total","rata","avg","tren","trend","yoy","mom","sum","top","rank"]) or any(c.isdigit() for c in ql):
        return "quant"
    if any(k in ql for k in ["mengapa","kenapa","bagaimana","kebijakan","definisi","prosedur","penjelasan"]):
        return "qual"
    return "hybrid"

def synthesize(question:str, sql_res:dict|None, passages:list[dict]|None)->str:
    ctx_sql = ""
    if sql_res:
        header = " | ".join(sql_res["columns"])
        rows = "\n".join(" | ".join(map(str,r)) for r in sql_res["rows"][:20])
        ctx_sql = f"SQL_RESULT:\n{sql_res['sql']}\n{header}\n{rows}\n"
    ctx_docs = ""
    if passages:
        ctx_docs = "DOC_SNIPPETS:\n" + "\n---\n".join([p["text"][:800] for p in passages])
    prompt = f"""Jawab ringkas & jelas (Bahasa Indonesia).
Pertanyaan: {question}
{ctx_sql}
{ctx_docs}
Sertakan angka kunci & kutipan pendek jika relevan."""
    return client.responses.create(model="gpt-5.1-mini", input=prompt).output_text
