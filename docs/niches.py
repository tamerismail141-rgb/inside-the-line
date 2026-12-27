# Scores 1-5 are editorial judgment informed by the research, NOT measured market data.
# For competition, difficulty and copyright, 5 = favourable (low competition / easy / low risk).
C="Demand Competition(5=low) Interest RPM Ease Evergreen Affiliate Sponsor AI-fit Copyright-safety Originality".split()
W=[1.5,1.2,1,1.2,1,1,.6,.8,1,1,1.2]
N="""Industrial engineering explained with worked examples|3 4 3 4 5 5 3 3 5 5 5
Manufacturing processes, animated|4 3 4 4 3 5 3 4 4 5 5
How everyday products are made (factory footage style)|5 1 5 3 2 5 2 3 2 2 3
General engineering explanations|5 1 5 4 2 5 3 4 3 4 4
Industrial machines|4 2 4 3 2 4 2 3 2 2 3
Consumer technology|5 1 5 4 2 2 5 4 3 3 2
Business education|5 1 4 5 4 4 4 4 4 4 3
Science documentaries|5 1 5 3 1 5 2 3 2 2 3
Personal finance|5 1 4 5 3 3 5 4 3 4 2
AI tools tutorials|5 1 4 4 3 1 5 4 3 4 3
Excel and spreadsheet skills|5 2 3 4 4 4 3 3 4 5 3
Supply chain and logistics|3 3 3 4 4 4 2 3 5 4 4
Electronics basics|4 2 4 3 3 5 4 4 3 4 3
Home improvement|5 2 4 4 1 4 5 3 1 3 2
History of inventions|4 2 4 3 3 5 2 2 3 2 3
Space and astronomy|5 1 5 2 3 4 2 2 3 3 2
Cars and how they work|5 1 5 4 2 4 3 3 2 3 3
Health education|5 1 4 4 3 4 3 3 2 3 2
Language learning|5 1 4 3 3 5 3 3 4 5 2
Product design and materials|3 3 4 4 3 5 3 3 4 4 5"""
rows=[(n,list(map(int,s.split()))) for n,s in (l.split("|") for l in N.splitlines())]
tot=lambda s: round(100*sum(a*b for a,b in zip(s,W))/(5*sum(W)),1)
rows.sort(key=lambda r:-tot(r[1]))
out=["# Niche scoring (20 niches)","","Scores are editorial judgment, not measured data. 5 is favourable in every column.","",
 "| Niche | Total | "+" | ".join(C)+" |","|"+"---|"*13]
out+=[f"| {n} | {tot(s)} | "+" | ".join(map(str,s))+" |" for n,s in rows]
open("docs/NICHES.md","w").write("\n".join(out)+"\n")
for n,s in rows[:5]: print(tot(s),n)
