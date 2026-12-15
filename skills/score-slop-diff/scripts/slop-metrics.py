#!/usr/bin/env python3
"""Metriques de slop d'un diff: churn, commentaires, duplication approx, tests."""
import subprocess, sys, re
from collections import Counter
def main():
    if len(sys.argv)!=3: print("usage: slop-metrics.py <base> <tete>"); return 2
    rng=f"{sys.argv[1]}...{sys.argv[2]}"
    num=subprocess.run(["git","diff","--numstat",rng],capture_output=True,text=True)
    if num.returncode: print(num.stderr.strip()); return 1
    files=[]; add=dele=test_add=0
    for line in num.stdout.splitlines():
        p=line.split("\t")
        if len(p)<3: continue
        a=int(p[0]) if p[0].isdigit() else 0; d=int(p[1]) if p[1].isdigit() else 0
        files.append(p[2]); add+=a; dele+=d
        if re.search(r'(test|spec)',p[2],re.I): test_add+=a
    diff=subprocess.run(["git","diff","-U0",rng],capture_output=True,text=True).stdout
    added=[l[1:].strip() for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++")]
    comments=[l for l in added if l.startswith(("//","#","/*","*"))]
    code=[l for l in added if len(l)>=25 and not l.startswith(("//","#","/*","*"))]
    dup=sum(c-1 for c in Counter(code).values() if c>1)
    print(f"fichiers: {len(files)}  churn: +{add}/-{dele}  lignes test ajoutees: {test_add}")
    print(f"commentaires ajoutes: {len(comments)} ({(100*len(comments)//max(len(added),1))}% des lignes ajoutees)")
    print(f"lignes de code dupliquees (approx, >=25 car.): {dup}")
    if add>300 and test_add==0: print("ALERTE: gros diff sans test ajoute")
    return 0
if __name__=="__main__": sys.exit(main())
