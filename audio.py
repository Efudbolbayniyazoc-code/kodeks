import json, re, os, asyncio, edge_tts
izoh = re.compile(r"(?m)^\s*(\(.*(tahririda|kiritilgan).*\)|Qarang:.*)\s*$")
async def main():
    os.makedirs("audio", exist_ok=True)
    for i in range(3):
        A = json.load(open("n%d.json" % i, encoding="utf-8"))
        for m in A:
            m[1] = izoh.sub("", m[1]).strip()
            m[2] = izoh.sub("", m[2]).strip()
            t = m[0] + "-modda. " + m[1] + "\n" + m[2]
            await edge_tts.Communicate(t, "uz-UZ-MadinaNeural").save("audio/n%d-%s.mp3" % (i, m[0]))
            print(i, m[0], "tayyor")
        json.dump(A, open("n%d.json" % i, "w", encoding="utf-8"), ensure_ascii=False)
    h = open("nizomlar.html", encoding="utf-8").read()
    if "new Audio" not in h:
        h = h.replace("home();\n</script>", '''new MutationObserver(()=>document.querySelectorAll("article:not([data-a])").forEach(e=>{e.dataset.a=1;const u=new Audio("audio/n"+N.indexOf(a.querySelector("h2").textContent)+"-"+e.textContent.split("-modda")[0]+".mp3");u.controls=true;u.preload="none";u.style.width="100%";e.append(u)})).observe(a,{childList:true});
document.addEventListener("play",e=>document.querySelectorAll("audio").forEach(x=>x!==e.target&&x.pause()),true);
home();
</script>''')
        h = h.replace('a.textContent="";', 'document.querySelectorAll("audio").forEach(x=>x.pause());a.textContent="";')
        open("nizomlar.html", "w", encoding="utf-8").write(h)
asyncio.run(main())
