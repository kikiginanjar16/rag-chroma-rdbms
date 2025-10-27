from sqlalchemy import text
from deps import Session
from openai import OpenAI

client = OpenAI()

SCHEMA_HINT = """
You have ONE PostgreSQL database with two schemas:
- oltp: orders(id,user_id,created_at,status,total_amount), order_items(id,order_id,product_id,qty,price)
- analytics: v_sales_daily(day,product_id,qty,revenue), dim_product(id,name,category)
Rules:
- Prefer analytics.* for aggregates/trends.
- Use qualified names (schema.table).
- Return ONLY a single SELECT statement ending with semicolon.
"""

def generate_sql(question:str)->str:
    prompt = f"{SCHEMA_HINT}\nQuestion: {question}\nSQL:"
    resp = client.responses.create(model="gpt-5.1-mini", input=prompt)
    sql = resp.output_text.strip().rstrip(";") + ";"
    lowered = sql.lower()
    if any(bad in lowered for bad in [" update ", " delete ", " insert ", " drop ", " alter ", ";--", " create "]) and "select" not in lowered.split()[0]:
        raise ValueError("Only SELECT is allowed")
    return sql

def run_sql(sql:str):
    s = Session()
    try:
        q = s.execute(text(sql))
        cols = list(q.keys())
        rows = [list(r) for r in q.fetchall()]
        return {"columns": cols, "rows": rows, "sql": sql}
    finally:
        s.close()
