import re, json, urllib.request
from html.parser import HTMLParser
class P(HTMLParser):
    out, skip, sup = [], 0, 0
    def tag(s, t, k):
        if t in ("script","style"): s.skip += k
        if t == "sup": s.sup += k
        if t in ("div","p","br","tr","li","h1","h2","h3","h4"): s.out.append("\n")
    def handle_starttag(s, t, a): s.tag(t, 1)
    def handle_endtag(s, t): s.tag(t, -1)
    def handle_data(s, d):
        if s.skip: return
        if s.sup and d.strip().isdigit(): d = "-" + d.strip()
        s.out.append(d)
p = P()
r = urllib.request.Request("https://lex.uz/docs/-111453", headers={"User-Agent":"Mozilla/5.0"})
p.feed(urllib.request.urlopen(r, timeout=90).read().decode())
M, c = {}, None
for x in "".join(p.out).split("\n") + ["I bob"]:
    x = " ".join(x.split())
    m = re.match(r"(\d+(?:-\d+)?)-modda\.\s*(.*)", x)
    if m or re.match(r"[IVXL]+(-\d+)? bob|.* BO.LIM|(UMUMIY|MAXSUS) QISM", x):
        if c and len(c[2]) >= len(M.get(c[0], ["","",""])[2]): M[c[0]] = c
        c = [m[1], m[2], ""] if m else None
    elif c and x and not x.startswith(("(","[","Qarang","LexUZ","Oldingi","Hujjat ","Audioni")):
        c[2] += x + "\n"
D = [v for v in M.values() if v[2]]
print("Topildi:", len(D))
if len(D) < 250: raise SystemExit("Kam chiqdi")
json.dump(D, open("jk.json","w"), ensure_ascii=False)
