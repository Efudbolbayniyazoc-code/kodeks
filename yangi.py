import sys, re, html, json, asyncio, subprocess, urllib.request, edge_tts
nom, url = sys.argv[1], sys.argv[2]
q = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
s = urllib.request.urlopen(q, timeout=60).read().decode("utf-8", "ignore")
s = re.sub(r"(?is)<(script|style).*?</\1>", "", s)
s = re.sub(r"(?i)</(div|p|tr|h\d)>|<br\s*/?>", "\n", s)
s = re.sub(r"(?i)<sup[^>]*>\s*(\d+)\s*</sup>", r"^\1", s)
s = html.unescape(re.sub(r"<[^>]+>", "", s)).replace("\xa0", " ")
s = re.sub(r"\[\s*(?:OKOZ|TSZ)[^\]]*\]", "", s)
for x in ["Ҳужжатга таклиф юбориш", "Аудиони тинглаш", "Ҳужжат элементидан ҳавола олиш", "Oldingi tahrirga qarang.", "LexUZ sharhi"]:
    s = s.replace(x, "")
s = "\n".join(x.strip() for x in s.splitlines() if x.strip())
s = re.split(r"(?m)^(?:O.zbekiston Respublikasi(?:ning)? Prezidenti\s+\w\.|Toshkent sh\.)", s)[0]
s = re.sub(r"(?m)^(\(.*(tahririda|kiritilgan).*\)|Qarang:.*|[IVX\d]+[ -](bob|BOB|bo.lim)\b.*)$", "", s)
p = re.split(r"(?m)^(\d+(?:\^\d+)?)-modda(?![a-z])\.?", s)
D = {}
for n, b in zip(p[1::2], p[2::2]):
    t, _, m = b.strip().partition("\n")
    D[n] = [n.replace("^", "-"), t.strip(), m.strip()]
A = sorted(D.values(), key=lambda m: [int(x) for x in m[0].split("-")])
if not A: sys.exit("Modda topilmadi, havolani tekshiring")
h = open("nizomlar.html", encoding="utf-8").read()
N = json.loads(re.search(r"const N=(\[.*?\]);", h).group(1))
if nom not in N: N.append(nom)
i = N.index(nom)
async def main():
    for m in A:
        await edge_tts.Communicate(m[0]+"-modda. "+m[1]+"\n"+m[2], "uz-UZ-MadinaNeural").save("audio/n%d-%s.mp3" % (i, m[0]))
        print(m[0], "/", A[-1][0], "tayyor")
asyncio.run(main())
json.dump(A, open("n%d.json" % i, "w", encoding="utf-8"), ensure_ascii=False)
h = re.sub(r"const N=\[.*?\];", lambda _: "const N="+json.dumps(N, ensure_ascii=False)+";", h)
open("nizomlar.html", "w", encoding="utf-8").write(h)
subprocess.run('git add audio nizomlar.html n*.json && git commit -m "Yangi nizom" && git pull --rebase --autostash -X theirs && git push', shell=True)
