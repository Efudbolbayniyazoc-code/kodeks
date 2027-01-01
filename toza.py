import re, json, glob
for f in glob.glob("k*.json"):
    D=json.load(open(f))
    for m in D:
        qatar=[]
        for x in m[2].split("\n"):
            x=x.strip()
            if not x or re.search("[\u0400-\u04FF]",x): continue
            if re.match(r"\(|\[|Qarang|Qo.shimcha ma.lumot|LexUZ|Oldingi tahrir|\d+-§",x): continue
            qatar.append(x)
        m[2]="\n".join(qatar)
    json.dump(D,open(f,"w"),ensure_ascii=False)
    print(f,"tazalandi")
