from pathlib import Path
n="chayei-hanefesh-pdf"; t="sitrei-torah-pdf"; g="moreh-nevuchim"
def ent(slug,term,forms,cat,senses,rel):
    p=Path(f"/home/user/sefer-forge/knowledge/lexicon/{slug}.yaml"); 
    if p.exists(): print("exists:",slug); return
    o=["# Lexicon entry. Format: knowledge/README.md. Check: python scripts/lexicon.py --check",f"term: {term}","forms:"]+[f"- {f}" for f in forms]+[f"category: {cat}","senses:"]
    for m,rs in senses:
        o+=["- meaning: '"+m.replace("'","''")+"'","  rests_on:"]
        for w,r,q in rs: o+=[f"  - work: {w}",f"    ref: '{r}'","    quote: '"+q.replace("'","''")+"'"]
    o+=["related:"]+[f"- {x}" for x in rel]+["status: draft","learned_from:","- discourses/011-sodot-hamoreh"]
    p.write_text("\n".join(o)+"\n",encoding="utf-8")
