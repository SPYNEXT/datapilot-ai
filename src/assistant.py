"""Rule-based analytics assistant (no external AI API)."""
import json,os
BASE=os.path.join(os.path.dirname(__file__),"..")
S=json.load(open(os.path.join(BASE,"data/summary.json")))
def answer(q):
    q=q.lower()
    if "region" in q:return max(S["by_region"],key=lambda k:S["by_region"][k]["revenue_ngn"])+" is top region."
    if "category" in q or "product" in q:return max(S["by_category"],key=lambda k:S["by_category"][k]["revenue_ngn"])+" is top category."
    if "margin" in q or "profit" in q:return f"Profit ₦{S['profit_ngn']:,}, margin {S['margin_pct']}%."
    if "return" in q:return f"Return rate {S['return_rate_pct']}%."
    if "recommend" in q:return S["auto_insights"][-1]
    return S["auto_insights"][0]
if __name__=="__main__":
    for q in ["top region","best category","profit margin","recommendation"]:print(q,"->",answer(q))
