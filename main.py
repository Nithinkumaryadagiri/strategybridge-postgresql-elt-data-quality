def quality_gate(rows):
    good,bad=[],[]
    for r in rows:
        reasons=[]
        if not r.get("transaction_id"): reasons.append("missing_id")
        if r.get("amount_eur") is None or r["amount_eur"]==0: reasons.append("bad_amount")
        if not r.get("booked_on"): reasons.append("missing_date")
        (bad if reasons else good).append({**r,"reasons":reasons} if reasons else r)
    return good,bad
def upsert(rows):
    """Idempotent merge keyed by transaction_id, mirroring PostgreSQL ON CONFLICT DO UPDATE."""
    table={}
    for r in rows: table[r["transaction_id"]]=r
    return list(table.values())
def reconciliation(rows,expected_total):
    total=round(sum(r["amount_eur"] for r in rows),2)
    return {"total":total,"expected":expected_total,"difference":round(total-expected_total,2),
            "status":"ok" if abs(total-expected_total)<0.01 else "investigate"}
UPSERT_SQL=("INSERT INTO core.transactions (transaction_id, booked_on, amount_eur) VALUES (%s,%s,%s) "
 "ON CONFLICT (transaction_id) DO UPDATE SET booked_on=EXCLUDED.booked_on, amount_eur=EXCLUDED.amount_eur;")
if __name__=="__main__":
    rows=[{"transaction_id":"t1","booked_on":"2026-11-01","amount_eur":120.5},{"transaction_id":"t1","booked_on":"2026-11-01","amount_eur":121.0}]
    print(upsert(rows)); print(reconciliation(upsert(rows),121.0)); print(UPSERT_SQL)
