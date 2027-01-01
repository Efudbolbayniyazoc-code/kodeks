import re, json, os
for i, f in enumerate(["bayroq", "gerb", "madhiya"]):
    t = open(f+".txt", encoding="utf-8").read() if os.path.exists(f+".txt") else ""
    p = re.split(r"(?m)^\s*(\d+(?:[-^]\d+|[¹²³⁴⁵⁶⁷⁸⁹])?)-modda(?![a-z])\.?", t)
    A = []
    for n, body in zip(p[1::2], p[2::2]):
        nom, _, matn = body.strip().partition("\n")
        A.append([n, nom, matn.strip()])
    A = list({m[0]: m for m in A}.values())
    for m in A: print(m[0], m[1][:30], len(m[2]))
    A.sort(key=lambda m: [int(x) for x in m[0].split("^")])
    for m in A: m[0] = m[0].replace("^", "-")
    json.dump(A, open("n%d.json" % i, "w", encoding="utf-8"), ensure_ascii=False)
    print(f, len(A), "ta modda")
