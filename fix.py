s = open("nizom.py", encoding="utf-8").read()
s = s.replace(r"-modda\.?", r"-modda(?![a-z])\.?")
s = s.replace("    json.dump(", "    A = list({m[0]: m for m in A}.values())\n    for m in A: print(m[0], m[1][:30], len(m[2]))\n    json.dump(")
open("nizom.py", "w", encoding="utf-8").write(s)
