import re, html, urllib.request
for f, d in [("bayroq",100122), ("gerb",17260), ("madhiya",38608)]:
    q = urllib.request.Request("https://lex.uz/docs/-%d" % d, headers={"User-Agent":"Mozilla/5.0"})
    s = urllib.request.urlopen(q, timeout=60).read().decode("utf-8", "ignore")
    s = re.sub(r"(?is)<(script|style).*?</\1>", "", s)
    s = re.sub(r"(?i)</(div|p|tr|h\d)>|<br\s*/?>", "\n", s)
    s = re.sub(r"(?i)<sup[^>]*>\s*(\d+)\s*</sup>", r"^\1", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s)).replace("\xa0", " ")
    L = [x.strip() for x in s.splitlines()]
    L = [x for x in L if x and not x.startswith(("Oldingi tahrirga", "LexUZ sharhi"))]
    t = "\n".join(L)
    t = re.split(r"(?m)^O.zbekiston Respublikasi(?:ning)? Prezidenti\s+I", t)[0]
    open(f+".txt", "w", encoding="utf-8").write(t)
