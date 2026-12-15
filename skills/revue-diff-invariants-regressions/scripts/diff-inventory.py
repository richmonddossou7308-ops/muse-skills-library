#!/usr/bin/env python3
"""Inventaire d'un diff git: churn, zones a risque, tests touches."""
import subprocess, sys, re
RISK=re.compile(r'(auth|login|session|password|payment|paiement|checkout|webhook|admin|migration|secret|\.env|upload|token)',re.I)
TEST=re.compile(r'(test|spec|__tests__)',re.I)
def main():
    if len(sys.argv)!=3: print("usage: diff-inventory.py <base> <tete>"); return 2
    out=subprocess.run(["git","diff","--numstat",f"{sys.argv[1]}...{sys.argv[2]}"],capture_output=True,text=True)
    if out.returncode: print(out.stderr.strip()); return 1
    files=[]; add=dele=0
    for line in out.stdout.splitlines():
        p=line.split("\t")
        if len(p)<3: continue
        a=int(p[0]) if p[0].isdigit() else 0; d=int(p[1]) if p[1].isdigit() else 0
        files.append((p[2],a,d)); add+=a; dele+=d
    risk=[f for f in files if RISK.search(f[0])]; tests=[f for f in files if TEST.search(f[0])]
    print(f"fichiers: {len(files)}  +{add}/-{dele} lignes")
    print(f"zones a risque ({len(risk)}): " + (", ".join(f[0] for f in risk) or "aucune"))
    print(f"tests touches ({len(tests)}): " + (", ".join(f[0] for f in tests) or "aucun"))
    for f,a,d in sorted(files,key=lambda x:-(x[1]+x[2]))[:15]: print(f"  +{a}/-{d} {f}")
    if risk and not tests: print("ALERTE: zone a risque sans test touche")
    return 0
if __name__=="__main__": sys.exit(main())
