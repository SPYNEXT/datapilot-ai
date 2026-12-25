import csv,os
BASE=os.path.join(os.path.dirname(__file__),"..")
rows=list(csv.DictReader(open(os.path.join(BASE,"data/sales.csv"))))
print(len(rows),"orders, revenue",sum(int(r["revenue_ngn"]) for r in rows))
