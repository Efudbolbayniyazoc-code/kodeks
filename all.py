import re, json, html, urllib.request
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0; s.sup=0
    def tag(s,t,k):
        if t in ("script","style"): s.skip+=k
        if t=="sup": s.sup+=k
        if t in ("div","p","br","tr","li","h1","h2","h3","h4"): s.out.append("\n")
    def handle_starttag(s,t,a): s.tag(t,1)
    def handle_endtag(s,t): s.tag(t,-1)
    def handle_data(s,d):
        if s.skip: return
        if s.sup and d.strip().isdigit(): d="-"+d.strip()
        s.out.append(d)
def olish(i, kalit, M):
    r=urllib.request.Request("https://lex.uz/docs/-"+i, headers={"User-Agent":"Mozilla/5.0"})
    h=urllib.request.urlopen(r,timeout=120).read().decode()
    t=re.search(r"<title>(.*?)</title>",h,re.S)
    if not t or kalit not in re.sub("[^a-z]","",html.unescape(t[1]).lower()): raise ValueError("boshqa hujjat chiqdi")
    p=P(); p.feed(h); c=None
    for x in "".join(p.out).split("\n")+["I bob"]:
        x=" ".join(x.split())
        m=re.match(r"(\d+(?:-\d+)?)-modda\.\s*(.*)",x)
        if m or re.match(r"[IVXL]+(-\d+)? bob|.* BO.LIM|(UMUMIY|MAXSUS) QISM",x):
            if c and len(c[2])>=len(M.get(c[0],["","",""])[2]): M[c[0]]=c
            c=[m[1],m[2],""] if m else None
        elif c and x and not x.startswith(("(","[","Qarang","LexUZ","Oldingi","Hujjat ","Audioni")): c[2]+=x+"\n"
K="""Jinoyat|jinoyatkodeksi|111453
Jinoyat-protsessual|jinoyatprotsessual|111460
Jinoyat-ijroiya|jinoyatijroiya|163629
Fuqarolik|fuqarolikkodeksi|111189,180552
Fuqarolik protsessual|fuqarolikprotsessual|3517337
Iqtisodiy protsessual|iqtisodiyprotsessual|3523891
Ma'muriy javobgarlik|mamuriyjavobgarlik|97664
Ma'muriy sud ishlari|mamuriysud|3527353
Mehnat|mehnatkodeksi|6257288
Oila|oilakodeksi|104720
Soliq|soliqkodeksi|4674902
Budjet|budjetkodeksi|2304138
Bojxona|bojxonakodeksi|2876354
Yer|yerkodeksi|152653
Suv|suvkodeksi|7655343
Uy-joy|uyjoykodeksi|106136
Shaharsozlik|shaharsozlik|5307951
Saylov|saylovkodeksi|4386848"""
R=[]
for n,row in enumerate(K.split("\n")):
    nom,kalit,ids=row.split("|"); M={}
    try:
        for i in ids.split(","): olish(i,kalit,M)
        D=[v for v in M.values() if v[2]]
        if not D: raise ValueError("modda topilmadi")
        json.dump(D,open("k%d.json"%n,"w"),ensure_ascii=False)
        R.append([nom+" kodeksi","k%d.json"%n])
        print("OK",nom,len(D))
    except Exception as e: print("XATO",nom,e)
json.dump(R,open("list.json","w"),ensure_ascii=False)
