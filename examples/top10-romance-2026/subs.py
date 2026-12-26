"""Lists the subtitle lines the reader saw in a clip, with their times. subs.py NAME..."""
import sys,re
for n in sys.argv[1:]:
    out=[]
    for l in open(f"work/text/{n}.tsv"):
        p=l.rstrip("\n").split("\t"); t=(int(p[0][-9:-4])-1)/3; q=[x for x in p[2].split(" / ") if re.search(r"[A-Za-z]{2}",x) and not re.search(r"(?i)crunch|©|committ|partner|shueisha|netflix|ETFLI|SB Creative|hyroll",x)]
        s=" ".join(q)
        if len(re.sub(r"\W","",s))<4: continue
        if out and (out[-1][2][:12]==s[:12] or out[-1][2][-10:]==s[-10:]) and t-out[-1][1]<1.1: out[-1][1]=t
        else: out.append([t,t,s])
    print(f"\n## {n}"); print("\n".join(f"{a:.1f}-{b+.33:.1f} {s[:120]}" for a,b,s in out if b>a))
