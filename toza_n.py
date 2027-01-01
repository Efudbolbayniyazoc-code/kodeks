import re
for f in ["bayroq", "gerb", "madhiya"]:
    t = open(f+".txt", encoding="utf-8").read()
    t = re.sub(r"\[\s*(?:OKOZ|TSZ)[^\]]*\]", "", t)
    for x in ["Ҳужжатга таклиф юбориш", "Аудиони тинглаш", "Ҳужжат элементидан ҳавола олиш"]:
        t = t.replace(x, "")
    t = re.sub(r"\n\s*\n+", "\n", t)
    open(f+".txt", "w", encoding="utf-8").write(t)
